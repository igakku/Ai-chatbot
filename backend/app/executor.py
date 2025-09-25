import matplotlib.pyplot as plt
import pandas as pd
import uuid
import os

class Executor:
    def __init__(self, db, llm):
        self.db = db
        self.llm = llm

    def build_schema_text(self):
        tables = self.db.list_tables()
        pieces = []
        for t in tables:
            df = self.db.table_preview(t, n=2)
            if df is None:
                pieces.append(f"Table {t}: inaccessible")
            else:
                cols = ", ".join([f"{c}:{str(df[c].dtype)}" for c in df.columns])
                pieces.append(f"Table {t} columns: {cols}")
        if not pieces:
            pieces = ["No tables found. You can upload CSVs via /api/upload-csv endpoint (multipart form)."]
        return "\n".join(pieces)

    def handle_question(self, question: str):
        schema = self.build_schema_text()
        sql = self.llm.generate_sql(schema, question)
        if not sql:
            raise Exception("LLM failed to generate SQL")
        df = self.db.run_query(sql)
        chart_paths = []
        if not df.empty:
            numeric = df.select_dtypes(include=['number']).columns.tolist()
            if len(numeric) >= 1 and len(df) > 1:
                x = range(len(df))
                y = df[numeric[0]]
                out_dir = os.path.join(os.getcwd(), 'data', 'charts')
                os.makedirs(out_dir, exist_ok=True)
                fname = os.path.join(out_dir, f"chart_{uuid.uuid4().hex}.png")
                plt.figure()
                plt.plot(x, y)
                plt.title(question[:80])
                plt.tight_layout()
                plt.savefig(fname)
                plt.close()
                chart_paths.append(fname)
        sample = df.head(20).to_dict(orient='records')
        answer = self.llm.explain_answer(schema, question, sql, str(sample))
        return {
            'sql': sql,
            'answer': answer,
            'table': sample,
            'chart_paths': chart_paths
        }
