from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class MaysonPlatformAuth(BaseModel):
    email: str
    password: str
    created_at: datetime.time


class ReadMaysonPlatformAuth(BaseModel):
    email: str
    password: str
    created_at: datetime.time
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: str
    email: str
    password: str
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    username: str
    email: str
    password: str
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    product_name: str
    description: Optional[str]=None
    price: Any
    created_at: Optional[datetime.time]=None


class ReadProducts(BaseModel):
    product_name: str
    description: Optional[str]=None
    price: Any
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


