from pydantic import BaseModel, Field

class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0)
    category: str = Field(..., min_length=1, max_lenght=50)
    date: str = Field(..., pattern=r"^\d{4}-^\d{2}-\d{2}$")

class ExpenseResponse(ExpenseCreate):
    id: int