import os
try:
    import openai
except Exception:
    openai = None
import json
import re

class LLM:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if openai and self.api_key:
            openai.api_key = self.api_key

    def generate_sql(self, schema_text: str, question: str) -> str:
        # If no API key available, return a safe placeholder SQL for local testing
        if not openai or not self.api_key:
            # naive fallback: try to select from the first table found in schema_text
            m = re.search(r"Table\s+(\w+)", schema_text)
            table = m.group(1) if m else 'uploaded'
            return f"SELECT * FROM {table} LIMIT 50"
        prompt = f"You are an expert SQL developer. The database schema is:\n{schema_text}\n\nGenerate a single SELECT query (no destructive statements) that answers the question: {question}\nReturn ONLY the SQL statement without explanation."
        resp = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
            max_tokens=800,
        )
        text = resp['choices'][0]['message']['content']
        # try to extract SQL code fences
        m = re.search(r"```(?:sql)?\n(.*?)```", text, re.S | re.I)
        if m:
            return m.group(1).strip()
        # otherwise return full text
        return text.strip()

    def explain_answer(self, schema_text: str, question: str, sql: str, rows_sample: str) -> str:
        if not openai or not self.api_key:
            return f"Query executed. Returned {len(rows_sample)} sample rows. SQL: {sql}"
        prompt = f"Schema:\n{schema_text}\nQuestion:\n{question}\nSQL:\n{sql}\nSample rows:\n{rows_sample}\n\nWrite a concise, human-friendly explanation of the result and any caveats."
        resp = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=400,
        )
        return resp['choices'][0]['message']['content']
