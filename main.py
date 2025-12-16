from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import sqlite3
from mistralai import Mistral

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all for POC
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



MISTRAL_API_KEY = "nl2oHSlc21tonz9KKwZ2aBwfhmoInqVK"

client = Mistral(api_key=MISTRAL_API_KEY)

DB_PATH = "poc.db"

SYSTEM_PROMPT = """
You are an expert SQL generator.
Convert the user question into a valid SQLite SQL query.
Return ONLY the SQL query.
Do NOT add explanations.
Do NOT use markdown.

Database schema:
products(product_id, product_name, price)
orders(order_id, product_id, quantity, status, created_at)
shipments(shipment_id, order_id, status, truck_available)
inventory(product_id, available_quantity)
"""

@app.post("/chat")
def chat(query: str):
    try:
        response = client.chat.complete(
            model="mistral-small-latest",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": query}
            ],
            temperature=0
        )

        sql = response.choices[0].message.content.strip()

# 🔒 Safety check: allow only SELECT queries
        if not sql.lower().startswith("select"):
            return {
                "error": "Only SELECT queries are allowed",
                "generated_sql": sql
            }
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute(sql)
        result = cur.fetchall()
        conn.close()

        return {
            "generated_sql": sql,
            "result": result
        }

    except Exception as e:
        return {"error": str(e)}
