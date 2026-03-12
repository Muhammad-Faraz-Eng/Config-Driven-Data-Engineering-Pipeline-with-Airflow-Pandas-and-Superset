from src.config.config_loader import ConfigLoader
from src.core.pipelines.base_pipeline import BasePipeline

from src.core.extractors.postgres_extractor import PostgresExtractor
from src.core.transformers.pandas_transformer import PandasTransformer
from src.core.loaders.postgres_loader import PostgresLoader

import psycopg2


def get_last_watermark(pipeline_name):
    conn = psycopg2.connect(
        host="postgres_dwh",
        database="postgres_dwh",
        user="postgres",
        password="postgres",
        port=5432,
    )

    cur = conn.cursor()

    cur.execute(
        """
            SELECT last_success_at
            FROM metadata.pipeline_state
            WHERE pipeline_name=%s
        """,
        (pipeline_name,),
    )

    result = cur.fetchone()

    conn.close()

    if result:
        return result[0]
    return None


def update_watermark(pipeline_name, timestamp):
    conn = psycopg2.connect(
        host="postgres_dwh",
        database="postgres_dwh",
        user="postgres",
        password="postgres",
        port=5432,
    )

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO metadata.pipeline_state(pipeline_name, last_success_at)
        VALUES(%s, %s)
        ON CONFLICT (pipeline_name)
        DO UPDATE SET last_success_at=EXCLUDED.last_success_at
        """,
        (pipeline_name, timestamp),
    )
    conn.commit()
    conn.close()


def run_pipeline(config_path):

    config = ConfigLoader.load(config_path)

    extractor = PostgresExtractor(connection=None)
    transformer = PandasTransformer()
    loader = PostgresLoader(connection=None)

    pipeline = BasePipeline(
        config=config, extractor=extractor, transformer=transformer, loader=loader
    )
    incremental_col = config.get("incremental_column")

    last_watermark = get_last_watermark(config["pipeline_name"]) if incremental_col else None

    df = pipeline.extract(last_watermark)

    if not isinstance(df, dict) and df.empty:
        print("No New data")
        return
    df_transformed = pipeline.transform(df)

    if incremental_col:
        max_ts = df_transformed[incremental_col].max()
        if hasattr(max_ts, "to_pydatetime"):
            max_ts = max_ts.to_pydatetime()
        elif hasattr(max_ts, "item"):
            max_ts = max_ts.item()
        update_watermark(config["pipeline_name"], max_ts)

    pipeline.loader.load(config["target_table"], df_transformed)
