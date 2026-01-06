# models.py
from pydantic import BaseModel


# Example data model for POST requests
class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None
