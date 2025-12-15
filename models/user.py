from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import Annotated, Literal, Optional
from uuid import UUID

# ------------------- User Models -------------------
class UserCreate(BaseModel):
    id: Annotated[UUID, Field(default=None, description="Unique UUID for User")]
    username: Annotated[str, Field(..., description="User name", example="Akanksha")]
    email: Annotated[EmailStr, Field(..., description="User Email", example="akanksha@example.com")]
    phone: Annotated[str, Field(..., description="User contact number")]
    gender: Annotated[Literal["Male", "Female", "Other"], Field(..., description="Gender")]
    status: Annotated[str, Field(..., description="Account status (Active/Inactive)", example="Active")]
    role: Annotated[str, Field(..., description="Role (Admin/User/Moderator)", example="Moderator")]

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    gender: Optional[Literal["Male", "Female", "Other"]] = None
    status: Optional[str] = None
    role: Optional[str] = None
