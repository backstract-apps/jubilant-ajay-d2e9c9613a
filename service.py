from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_customers(request: Request, db: Session):

    query = db.query(models.Customers)

    customers_all = query.all()
    customers_all = (
        [new_data.to_dict() for new_data in customers_all]
        if customers_all
        else customers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_all": customers_all},
    }
    return res


async def get_customers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    customers_one = query.first()

    customers_one = (
        (
            customers_one.to_dict()
            if hasattr(customers_one, "to_dict")
            else vars(customers_one)
        )
        if customers_one
        else customers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_one": customers_one},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import datetime
    import jwt

    secret_key = """-----BEGIN PRIVATE KEY-----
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
YaWcIH0KgeHsVDT+8XPWHu3abQCgYCA=
-----END PRIVATE KEY-----
"""
    bs_jwt_payload = {
        "exp": int(datetime.datetime.now(datetime.timezone.utc).timestamp() + 43200),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password

    record_to_be_added = {"email": email, "password": password}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_customers(
    request: Request,
    db: Session,
    raw_data: schemas.PostCustomers,
):
    email: str = raw_data.email
    password: str = raw_data.password

    record_to_be_added = {"email": email, "password": password}
    new_customers = models.Customers(**record_to_be_added)
    db.add(new_customers)
    db.commit()
    db.refresh(new_customers)
    customers_inserted_record = new_customers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_inserted_record": customers_inserted_record},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_customers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        customers_deleted = record_to_delete.to_dict()
    else:
        customers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_deleted": customers_deleted},
    }
    return res


async def get_admins_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Admins)
    query = query.filter(and_(models.Admins.id == id))

    admins_one = query.first()

    admins_one = (
        (admins_one.to_dict() if hasattr(admins_one, "to_dict") else vars(admins_one))
        if admins_one
        else admins_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admins_one": admins_one},
    }
    return res


async def post_admins(
    request: Request,
    db: Session,
    raw_data: schemas.PostAdmins,
):
    email: str = raw_data.email
    password: str = raw_data.password

    record_to_be_added = {"email": email, "password": password}
    new_admins = models.Admins(**record_to_be_added)
    db.add(new_admins)
    db.commit()
    db.refresh(new_admins)
    admins_inserted_record = new_admins.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admins_inserted_record": admins_inserted_record},
    }
    return res


async def delete_admins_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Admins)
    query = query.filter(and_(models.Admins.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        admins_deleted = record_to_delete.to_dict()
    else:
        admins_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admins_deleted": admins_deleted},
    }
    return res


async def get_admins(request: Request, db: Session):

    query = db.query(models.Admins)

    admins_all = query.all()
    admins_all = (
        [new_data.to_dict() for new_data in admins_all] if admins_all else admins_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admins_all": admins_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_customers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutCustomersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Customers)
    query = query.filter(and_(models.Customers.id == id))
    customers_edited_record = query.first()

    if customers_edited_record:
        for key, value in {"id": id, "email": email, "password": password}.items():
            setattr(customers_edited_record, key, value)

        db.commit()

        db.refresh(customers_edited_record)

        customers_edited_record = (
            customers_edited_record.to_dict()
            if hasattr(customers_edited_record, "to_dict")
            else vars(customers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"customers_edited_record": customers_edited_record},
    }
    return res


async def put_admins_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAdminsId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Admins)
    query = query.filter(and_(models.Admins.id == id))
    admins_edited_record = query.first()

    if admins_edited_record:
        for key, value in {"id": id, "email": email, "password": password}.items():
            setattr(admins_edited_record, key, value)

        db.commit()

        db.refresh(admins_edited_record)

        admins_edited_record = (
            admins_edited_record.to_dict()
            if hasattr(admins_edited_record, "to_dict")
            else vars(admins_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admins_edited_record": admins_edited_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {"id": id, "email": email, "password": password}.items():
            setattr(users_edited_record, key, value)

        db.commit()

        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
