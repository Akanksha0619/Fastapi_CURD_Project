from fastapi import APIRouter, HTTPException
from models.user import UserCreate, UserUpdate
from unit.user import load_users, save_users
from unit.author import load_data1
import uuid
from datetime import datetime

router = APIRouter()

@router.post("/create")
def create_user(user: UserCreate):
    users = load_users()
    if any(u["email"] == user.email for u in users):
        raise HTTPException(400, "User already exists")

    data = user.model_dump()
    data["id"] = str(uuid.uuid4())
    data["created_at"] = datetime.utcnow().isoformat()
    data["updated_at"] = datetime.utcnow().isoformat()

    users.append(data)
    save_users(users)
    return data

@router.get("/list")
def list_users():
    return load_users()

@router.get("/{user_id}")
def get_user(user_id: str):
    for u in load_users():
        if u["id"] == user_id:
            return u
    raise HTTPException(404, "User not found")

@router.put("/{user_id}")
def update_user(user_id: str, user: UserUpdate):
    users = load_users()
    for i, u in enumerate(users):
        if u["id"] == user_id:
            for k, v in user.model_dump(exclude_unset=True).items():
                u[k] = v
            u["updated_at"] = datetime.utcnow().isoformat()
            users[i] = u
            save_users(users)
            return {"message": "User updated"}
    raise HTTPException(404, "User not found")

@router.delete("/{user_id}")
def delete_user(user_id: str):
    authors = load_data1()
    if any(a["user_id"] == user_id for a in authors):
        raise HTTPException(400, "Cannot delete user with authors")

    users = [u for u in load_users() if u["id"] != user_id]
    save_users(users)
    return {"message": "User deleted"}
