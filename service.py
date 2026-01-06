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
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_clients(db: Session, raw_data: schemas.PostClients):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    email: str = raw_data.email
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "first_name": first_name,
        "phone_number": phone_number,
        "created_at_dt": created_at_dt,
    }
    new_clients = models.Clients(**record_to_be_added)
    db.add(new_clients)
    db.commit()
    # db.refresh(new_clients)
    clients_inserted_record = new_clients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_inserted_record": clients_inserted_record},
    }
    return res


async def get_clients(db: Session):

    query = db.query(models.Clients)

    clients_all = query.all()
    clients_all = (
        [new_data.to_dict() for new_data in clients_all] if clients_all else clients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_all": clients_all},
    }
    return res


async def get_sale_line_items(db: Session):

    query = db.query(models.SaleLineItems)

    sale_line_items_all = query.all()
    sale_line_items_all = (
        [new_data.to_dict() for new_data in sale_line_items_all]
        if sale_line_items_all
        else sale_line_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_line_items_all": sale_line_items_all},
    }
    return res


async def post_appointments(db: Session, raw_data: schemas.PostAppointments):
    client_id: int = raw_data.client_id
    staff_id: int = raw_data.staff_id
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "staff_id": staff_id,
        "client_id": client_id,
        "created_at_dt": created_at_dt,
        "start_time_dt": start_time_dt,
    }
    new_appointments = models.Appointments(**record_to_be_added)
    db.add(new_appointments)
    db.commit()
    # db.refresh(new_appointments)
    appointments_inserted_record = new_appointments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_inserted_record": appointments_inserted_record},
    }
    return res


async def get_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    clients_one = query.first()

    clients_one = (
        (
            clients_one.to_dict()
            if hasattr(clients_one, "to_dict")
            else vars(clients_one)
        )
        if clients_one
        else clients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_one": clients_one},
    }
    return res


async def get_staff_members(db: Session):

    query = db.query(models.StaffMembers)

    staff_members_all = query.all()
    staff_members_all = (
        [new_data.to_dict() for new_data in staff_members_all]
        if staff_members_all
        else staff_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"staff_members_all": staff_members_all},
    }
    return res


async def put_clients_id(db: Session, raw_data: schemas.PutClientsId):
    id: int = raw_data.id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    email: str = raw_data.email
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))
    clients_edited_record = query.first()

    if clients_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "last_name": last_name,
            "first_name": first_name,
            "phone_number": phone_number,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(clients_edited_record, key, value)

        db.commit()

        # db.refresh(clients_edited_record)

        clients_edited_record = (
            clients_edited_record.to_dict()
            if hasattr(clients_edited_record, "to_dict")
            else vars(clients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_edited_record": clients_edited_record},
    }
    return res


async def delete_clients_id(db: Session, id: int):

    query = db.query(models.Clients)
    query = query.filter(and_(models.Clients.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        clients_deleted = record_to_delete.to_dict()
    else:
        clients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"clients_deleted": clients_deleted},
    }
    return res


async def get_sale_line_items_id(db: Session, id: int):

    query = db.query(models.SaleLineItems)
    query = query.filter(and_(models.SaleLineItems.id == id))

    sale_line_items_one = query.first()

    sale_line_items_one = (
        (
            sale_line_items_one.to_dict()
            if hasattr(sale_line_items_one, "to_dict")
            else vars(sale_line_items_one)
        )
        if sale_line_items_one
        else sale_line_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_line_items_one": sale_line_items_one},
    }
    return res


async def post_sale_line_items(db: Session, raw_data: schemas.PostSaleLineItems):
    appointment_id: int = raw_data.appointment_id
    item_id: int = raw_data.item_id
    quantity: int = raw_data.quantity
    unit_price_sold: float = raw_data.unit_price_sold
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "item_id": item_id,
        "quantity": quantity,
        "created_at_dt": created_at_dt,
        "appointment_id": appointment_id,
        "unit_price_sold": unit_price_sold,
    }
    new_sale_line_items = models.SaleLineItems(**record_to_be_added)
    db.add(new_sale_line_items)
    db.commit()
    # db.refresh(new_sale_line_items)
    sale_line_items_inserted_record = new_sale_line_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_line_items_inserted_record": sale_line_items_inserted_record},
    }
    return res


async def put_sale_line_items_id(db: Session, raw_data: schemas.PutSaleLineItemsId):
    id: int = raw_data.id
    appointment_id: int = raw_data.appointment_id
    item_id: int = raw_data.item_id
    quantity: int = raw_data.quantity
    unit_price_sold: float = raw_data.unit_price_sold
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.SaleLineItems)
    query = query.filter(and_(models.SaleLineItems.id == id))
    sale_line_items_edited_record = query.first()

    if sale_line_items_edited_record:
        for key, value in {
            "id": id,
            "item_id": item_id,
            "quantity": quantity,
            "created_at_dt": created_at_dt,
            "appointment_id": appointment_id,
            "unit_price_sold": unit_price_sold,
        }.items():
            setattr(sale_line_items_edited_record, key, value)

        db.commit()

        # db.refresh(sale_line_items_edited_record)

        sale_line_items_edited_record = (
            sale_line_items_edited_record.to_dict()
            if hasattr(sale_line_items_edited_record, "to_dict")
            else vars(sale_line_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_line_items_edited_record": sale_line_items_edited_record},
    }
    return res


async def delete_sale_line_items_id(db: Session, id: int):

    query = db.query(models.SaleLineItems)
    query = query.filter(and_(models.SaleLineItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        sale_line_items_deleted = record_to_delete.to_dict()
    else:
        sale_line_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"sale_line_items_deleted": sale_line_items_deleted},
    }
    return res


async def get_items_id(db: Session, id: int):

    query = db.query(models.Items)
    query = query.filter(and_(models.Items.id == id))

    items_one = query.first()

    items_one = (
        (items_one.to_dict() if hasattr(items_one, "to_dict") else vars(items_one))
        if items_one
        else items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_one": items_one},
    }
    return res


async def get_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    appointments_one = query.first()

    appointments_one = (
        (
            appointments_one.to_dict()
            if hasattr(appointments_one, "to_dict")
            else vars(appointments_one)
        )
        if appointments_one
        else appointments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_one": appointments_one},
    }
    return res


async def put_items_id(db: Session, raw_data: schemas.PutItemsId):
    id: int = raw_data.id
    name: str = raw_data.name
    item_type: str = raw_data.item_type
    base_price: float = raw_data.base_price
    stock_level: int = raw_data.stock_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Items)
    query = query.filter(and_(models.Items.id == id))
    items_edited_record = query.first()

    if items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "item_type": item_type,
            "base_price": base_price,
            "stock_level": stock_level,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(items_edited_record, key, value)

        db.commit()

        # db.refresh(items_edited_record)

        items_edited_record = (
            items_edited_record.to_dict()
            if hasattr(items_edited_record, "to_dict")
            else vars(items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_edited_record": items_edited_record},
    }
    return res


async def delete_items_id(db: Session, id: int):

    query = db.query(models.Items)
    query = query.filter(and_(models.Items.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        items_deleted = record_to_delete.to_dict()
    else:
        items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_deleted": items_deleted},
    }
    return res


async def put_appointments_id(db: Session, raw_data: schemas.PutAppointmentsId):
    id: int = raw_data.id
    client_id: int = raw_data.client_id
    staff_id: int = raw_data.staff_id
    start_time_dt: str = convert_to_datetime(raw_data.start_time_dt)
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))
    appointments_edited_record = query.first()

    if appointments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "staff_id": staff_id,
            "client_id": client_id,
            "created_at_dt": created_at_dt,
            "start_time_dt": start_time_dt,
        }.items():
            setattr(appointments_edited_record, key, value)

        db.commit()

        # db.refresh(appointments_edited_record)

        appointments_edited_record = (
            appointments_edited_record.to_dict()
            if hasattr(appointments_edited_record, "to_dict")
            else vars(appointments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_edited_record": appointments_edited_record},
    }
    return res


async def delete_appointments_id(db: Session, id: int):

    query = db.query(models.Appointments)
    query = query.filter(and_(models.Appointments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        appointments_deleted = record_to_delete.to_dict()
    else:
        appointments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_deleted": appointments_deleted},
    }
    return res


async def get_staff_members_id(db: Session, id: int):

    query = db.query(models.StaffMembers)
    query = query.filter(and_(models.StaffMembers.id == id))

    staff_members_one = query.first()

    staff_members_one = (
        (
            staff_members_one.to_dict()
            if hasattr(staff_members_one, "to_dict")
            else vars(staff_members_one)
        )
        if staff_members_one
        else staff_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"staff_members_one": staff_members_one},
    }
    return res


async def post_staff_members(db: Session, raw_data: schemas.PostStaffMembers):
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    commission_rate: float = raw_data.commission_rate
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "last_name": last_name,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "commission_rate": commission_rate,
    }
    new_staff_members = models.StaffMembers(**record_to_be_added)
    db.add(new_staff_members)
    db.commit()
    # db.refresh(new_staff_members)
    staff_members_inserted_record = new_staff_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"staff_members_inserted_record": staff_members_inserted_record},
    }
    return res


async def put_staff_members_id(db: Session, raw_data: schemas.PutStaffMembersId):
    id: int = raw_data.id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    role: str = raw_data.role
    commission_rate: float = raw_data.commission_rate
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.StaffMembers)
    query = query.filter(and_(models.StaffMembers.id == id))
    staff_members_edited_record = query.first()

    if staff_members_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "last_name": last_name,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "commission_rate": commission_rate,
        }.items():
            setattr(staff_members_edited_record, key, value)

        db.commit()

        # db.refresh(staff_members_edited_record)

        staff_members_edited_record = (
            staff_members_edited_record.to_dict()
            if hasattr(staff_members_edited_record, "to_dict")
            else vars(staff_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"staff_members_edited_record": staff_members_edited_record},
    }
    return res


async def delete_staff_members_id(db: Session, id: int):

    query = db.query(models.StaffMembers)
    query = query.filter(and_(models.StaffMembers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        staff_members_deleted = record_to_delete.to_dict()
    else:
        staff_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"staff_members_deleted": staff_members_deleted},
    }
    return res


async def get_items(db: Session):

    query = db.query(models.Items)

    items_all = query.all()
    items_all = (
        [new_data.to_dict() for new_data in items_all] if items_all else items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_all": items_all},
    }
    return res


async def get_appointments(db: Session):

    query = db.query(models.Appointments)

    appointments_all = query.all()
    appointments_all = (
        [new_data.to_dict() for new_data in appointments_all]
        if appointments_all
        else appointments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"appointments_all": appointments_all},
    }
    return res


async def post_items(db: Session, raw_data: schemas.PostItems):
    name: str = raw_data.name
    item_type: str = raw_data.item_type
    base_price: float = raw_data.base_price
    stock_level: int = raw_data.stock_level
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "item_type": item_type,
        "base_price": base_price,
        "stock_level": stock_level,
        "created_at_dt": created_at_dt,
    }
    new_items = models.Items(**record_to_be_added)
    db.add(new_items)
    db.commit()
    # db.refresh(new_items)
    items_inserted_record = new_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"items_inserted_record": items_inserted_record},
    }
    return res
