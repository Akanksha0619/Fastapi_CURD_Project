from fastapi import APIRouter, HTTPException, Query
from models.author import AuthorCreate, AuthorUpdate
import json, uuid
from datetime import datetime
from unit.author import load_data1, save_data1

router = APIRouter()   # <-- Create router object

# ----------------------- Author Create -----------------------

@router.post("/create_author")
def add_author(author: AuthorCreate):
    data = load_data1()

    if any(d.get("id") == author.id or d.get("email") == author.email for d in data):
        raise HTTPException(status_code=400, detail="Author already exists")

    author_dict = author.model_dump()
    author_dict["id"] = str(uuid.uuid4())
    author_dict["created_at"] = datetime.utcnow().isoformat()
    author_dict["updated_at"] = datetime.utcnow().isoformat()

    data.append(author_dict)
    save_data1(data)
    return {"message": "Author created successfully"}

# ----------------------- View All Authors -----------------------

@router.get("/view_author")
def view_author(sort_by: str = Query(...), order: str = Query("asc")):

    valid_fields = ["id", "authorname"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field, choose {valid_fields}")

    data = load_data1()
    reverse_order = (order == "desc")

    return sorted(data, key=lambda x: x.get(sort_by), reverse=reverse_order)

# ----------------------- View Single Author -----------------------

@router.get("/author/{author_id}")
def get_author(author_id: str):
    data = load_data1()

    for author in data:
        if author.get("id") == author_id:
            return author
    raise HTTPException(status_code=404, detail="Author not found")

# ----------------------- Update Author -----------------------

@router.put("/author/{author_id}")
def update_author(author_id: str, author: AuthorUpdate):
    data = load_data1()

    for idx, a in enumerate(data):
        if a.get("id") == author_id:

            updated_data = a.copy()
            updates = author.model_dump(exclude_unset=True)

            for k, v in updates.items():
                updated_data[k] = v

            updated_data["updated_at"] = datetime.utcnow().isoformat()
            data[idx] = updated_data

            save_data1(data)
            return {"message": "Author updated successfully"}

    raise HTTPException(status_code=404, detail="Author not found")

# ----------------------- Delete Author -----------------------

@router.delete("/author/{author_id}")
def delete_author(author_id: str):
    data = load_data1()

    for idx, a in enumerate(data):
        if a.get("id") == author_id:
            data.pop(idx)
            save_data1(data)
            return {"message": "Author deleted successfully"}

    raise HTTPException(status_code=404, detail="Author not found")

