import duckdb
import pandas as pd
import os

class Database:
    def __init__(self, path=':memory:'):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.conn = duckdb.connect(database=path)

    def list_tables(self):
        try:
            res = self.conn.execute("SHOW TABLES").fetchall()
            return [r[0] for r in res]
        except Exception:
            return []

    def table_preview(self, table, n=5):
        q = f"SELECT * FROM {table} LIMIT {n}"
        try:
            df = self.conn.execute(q).df()
            return df
        except Exception:
            return None

    def run_query(self, sql, limit=10000):
        low = sql.strip().lower()
        if any(word in low for word in ["drop ", "delete ", "update ", "insert ", "create "]):
            raise Exception("Destructive statements are not allowed")
        # enforce a limit if none provided
        if "limit" not in low:
            sql = f"{sql.strip().rstrip(';')} LIMIT {limit}"
        df = self.conn.execute(sql).df()
        return df

    def ingest_csv(self, filepath, table_name):
        df = pd.read_csv(filepath)
        # register as a view/table in DuckDB connection (register uses the dataframe)
        self.conn.register(table_name, df)
        return True
