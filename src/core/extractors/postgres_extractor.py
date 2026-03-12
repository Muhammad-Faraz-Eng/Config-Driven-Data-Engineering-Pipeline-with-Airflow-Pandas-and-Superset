import pandas as pd
import psycopg2

from src.core.extractors.base_extractor import BaseExtractor


class PostgresExtractor(BaseExtractor):
    def extract(self, query):
        conn = psycopg2.connect(
            host="postgres_dwh",
            database="postgres_dwh",
            user="postgres",
            password="postgres",
            port=5432,
        )
        df = pd.read_sql(query, conn)
        conn.close()

        print(f"Extracted {len(df)} rows")

        return df
