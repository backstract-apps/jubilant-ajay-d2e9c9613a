from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: str
    password: str


class ReadUsers(BaseModel):
    email: str
    password: str
    class Config:
        from_attributes = True


class Admins(BaseModel):
    email: str
    password: str


class ReadAdmins(BaseModel):
    email: str
    password: str
    class Config:
        from_attributes = True


class Customers(BaseModel):
    email: str
    password: str


class ReadCustomers(BaseModel):
    email: str
    password: str
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=150)
    password: str = Field(..., max_length=255)

    class Config:
        from_attributes = True



class PostCustomers(BaseModel):
    email: str = Field(..., max_length=150)
    password: str = Field(..., max_length=255)

    class Config:
        from_attributes = True



class PostAdmins(BaseModel):
    email: str = Field(..., max_length=150)
    password: str = Field(..., max_length=255)

    class Config:
        from_attributes = True



class PutCustomersId(BaseModel):
    id: Any = Field(...)
    email: str = Field(..., max_length=150)
    password: str = Field(..., max_length=255)

    class Config:
        from_attributes = True



class PutAdminsId(BaseModel):
    id: Any = Field(...)
    email: str = Field(..., max_length=150)
    password: str = Field(..., max_length=255)

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Any = Field(...)
    email: str = Field(..., max_length=150)
    password: str = Field(..., max_length=255)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetCustomersIdQueryParams(BaseModel):
    """Query parameter validation for get_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCustomersIdQueryParams(BaseModel):
    """Query parameter validation for delete_customers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminsIdQueryParams(BaseModel):
    """Query parameter validation for get_admins_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminsIdQueryParams(BaseModel):
    """Query parameter validation for delete_admins_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
