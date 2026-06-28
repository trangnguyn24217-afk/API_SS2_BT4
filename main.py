from fastapi import FastAPI
from typing import List, Dict, Any

app = FastAPI(
    title="Bookstore API",
    description="API quản lý sách nhà sách"
)

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]


@app.get("/books/low-stock")
def get_low_stock_books() -> Dict[str, Any]:
    low_stock_books = []
    
    for book in books:
        if "quantity" not in book:
            continue
        
        if book["quantity"] < 0:
            continue
        
        if book["quantity"] <= 5:
            low_stock_books.append(book)
    
    if low_stock_books:
        response = {
            "message": "Danh sách sách sắp hết hàng",
            "data": low_stock_books
        }
    else:
        response = {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    
    return response

