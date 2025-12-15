from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import Annotated, Literal, Optional
import json
from uuid import UUID


# ----------------------- Book Models -----------------------

class Book(BaseModel):
    id: Annotated[UUID, Field(..., description="Book ID")]
    title: Annotated [str, Field(..., description="Book Title")]
    description: Annotated[str, Field(..., description="Book Description")]
    published_year: Annotated[int, Field(..., description="Published Year")]
    price: Annotated[float, Field(..., description="Book Price")]
    isbn: Annotated[str, Field(..., description="ISBN Number")]
    stock: Annotated[int, Field(..., description="Stock Available")]
    status: Annotated[str, Field(..., description="Book Status")]

class Bookupdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    published_year: Optional[int] = None
    price: Optional[float] = None
    isbn: Optional[str] = None
    stock: Optional[int] = None
    status: Optional[str] = None

