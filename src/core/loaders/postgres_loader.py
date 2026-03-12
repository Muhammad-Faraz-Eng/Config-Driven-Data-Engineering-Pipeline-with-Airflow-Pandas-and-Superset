from sqlalchemy import create_engine
from src.core.loaders.base_loader import BaseLoader


class PostgresLoader(BaseLoader):
    def load(self, table, df):
        engine = create_engine(
            "postgresql+psycopg2://postgres:postgres@postgres_dwh:5432/postgres_dwh"
        )

        df.to_sql(
            table.split(".")[1],
            engine,
            schema=table.split(".")[0],
            if_exists="append",
            index=False,
        )

        print(f"Loaded {len(df)} rows into {table}")
