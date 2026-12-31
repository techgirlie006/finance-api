from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from app.database import get_connection, init_db
from app.schemas import ExpenseCreate, ExpenseResponse

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(title="Personal Finance API", lifespan=lifespan)

@app.post("/expenses", response_model=ExpenseResponse, status_code=201)
def create_expense(expense: ExpenseCreate):
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO expenses (title, amount, category, expense, date) VALUES (?, ?, ?, ?)",
            (expense.title, expense.amount, expense.category, expense.date),
        )
        new_id = cursor.lastrowid
    return {**expense.model_dump(), "id": new_id}

@app.get("/expenses", response_model=list[ExpenseResponse])
def list_expenses():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM expenses ORDER BY date DESC").fetchall()
        return [dict(row)for row in rows]

@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM WHERE id= ?", (expense_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detal="Expense not found")



