from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field, EmailStr
from datetime import datetime
from typing import Annotated, Literal, Optional
import json
from uuid import UUID

# ----------------------- Author Models -----------------------

class AuthorCreate(BaseModel):
    id: Annotated[UUID, Field(...)]
    authorname: Annotated[str, Field(...)]
    email: Annotated[EmailStr, Field(...)]
    country: Annotated[str, Field(...)]
    status: Annotated[str, Field(...)]

class AuthorUpdate(BaseModel):
    authorname: Optional[str] = None
    email: Optional[EmailStr] = None
    country: Optional[str] = None
    status: Optional[str] = None