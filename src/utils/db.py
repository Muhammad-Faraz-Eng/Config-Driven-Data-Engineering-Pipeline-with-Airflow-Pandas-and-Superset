import psycopg2
from contextlib import contextmanager


class PostgresConnection:
    def __init__(self, host, db, user, password, port=5432):
        self.host = host
        self.db = db
        self.user = user
        self.password = password
        self.port = port

    def connect(self):
        return psycopg2.connect(
            host=self.host,
            database=self.db,
            user=self.user,
            password=self.password,
            port=self.port,
        )

    @contextmanager
    def cursor(self):
        conn = self.connect()
        cur = conn.cursor()
        try:
            yield cur
            conn.commit()
        finally:
            cur.close()
            conn.close()
