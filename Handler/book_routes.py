from fastapi import APIRouter, HTTPException, Query
from models.book import Book, Bookupdate
from unit.book import load_data2, save_data2
import json, uuid
from datetime import datetime

router = APIRouter()   # <-- Create router object



# ----------------------- Create Book -----------------------

@router.post("/create_book")
def add_book(book: Book):
    data = load_data2()

    if any(d.get("id") == book.id for d in data):
        raise HTTPException(status_code=400, detail="Book already exists")

    book_dict = book.model_dump()
    book_dict["id"] = str(uuid.uuid4())
    book_dict["created_at"] = datetime.utcnow().isoformat()
    book_dict["updated_at"] = datetime.utcnow().isoformat()

    data.append(book_dict)
    save_data2(data)
    return {"message": "Book created successfully"}


# ----------------------- View All Books -----------------------

@router.get("/view_book")
def view_book(sort_by: str = Query("id"), order: str = Query("asc")):
    data = load_data2()
    reverse_order = True if order == "desc" else False

    sorted_data = sorted(data, key=lambda x: x.get(sort_by, ""), reverse=reverse_order)
    return sorted_data


# ----------------------- View Single Book -----------------------

@router.get("/book/{book_id}")
def get_book(book_id: str):
    data = load_data2()
    for book in data:
        if book.get("id") == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")


# ----------------------- Update Book -----------------------

@router.put("/book/{book_id}")
def update_book(book_id: str, book: Bookupdate):
    data = load_data2()

    for idx, b in enumerate(data):
        if b.get("id") == book_id:

            updated_data = b.copy()
            updates = book.model_dump(exclude_unset=True)

            for k, v in updates.items():
                updated_data[k] = v

            updated_data["updated_at"] = datetime.utcnow().isoformat()
            data[idx] = updated_data

            save_data2(data)
            return {"message": "Book updated successfully"}

    raise HTTPException(status_code=404, detail="Book not found")


# ----------------------- Delete Book -----------------------

@router.delete("/book/{book_id}")
def delete_book(book_id: str):
    data = load_data2()

    for idx, b in enumerate(data):
        if b.get("id") == book_id:
            data.pop(idx)
            save_data2(data)
            return {"message": "Book deleted successfully"}

    raise HTTPException(status_code=404, detail="Book not found")


 