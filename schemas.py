from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Clients(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadClients(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StaffMembers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    commission_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadStaffMembers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    commission_rate: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Items(BaseModel):
    name: Optional[str]=None
    item_type: Optional[str]=None
    base_price: Optional[float]=None
    stock_level: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadItems(BaseModel):
    name: Optional[str]=None
    item_type: Optional[str]=None
    base_price: Optional[float]=None
    stock_level: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Appointments(BaseModel):
    client_id: Optional[int]=None
    staff_id: Optional[int]=None
    start_time_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAppointments(BaseModel):
    client_id: Optional[int]=None
    staff_id: Optional[int]=None
    start_time_dt: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class SaleLineItems(BaseModel):
    appointment_id: Optional[int]=None
    item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price_sold: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadSaleLineItems(BaseModel):
    appointment_id: Optional[int]=None
    item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price_sold: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostClients(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    client_id: Optional[int]=None
    staff_id: Optional[int]=None
    start_time_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutClientsId(BaseModel):
    id: int = Field(...)
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    email: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSaleLineItems(BaseModel):
    appointment_id: Optional[int]=None
    item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price_sold: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSaleLineItemsId(BaseModel):
    id: int = Field(...)
    appointment_id: Optional[int]=None
    item_id: Optional[int]=None
    quantity: Optional[int]=None
    unit_price_sold: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutItemsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    item_type: Optional[str]=None
    base_price: Optional[Any]=None
    stock_level: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: int = Field(...)
    client_id: Optional[int]=None
    staff_id: Optional[int]=None
    start_time_dt: Optional[str]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStaffMembers(BaseModel):
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    commission_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStaffMembersId(BaseModel):
    id: int = Field(...)
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    role: Optional[str]=None
    commission_rate: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostItems(BaseModel):
    name: Optional[str]=None
    item_type: Optional[str]=None
    base_price: Optional[Any]=None
    stock_level: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetClientsIdQueryParams(BaseModel):
    """Query parameter validation for get_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteClientsIdQueryParams(BaseModel):
    """Query parameter validation for delete_clients_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSaleLineItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_sale_line_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSaleLineItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_sale_line_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStaffMembersIdQueryParams(BaseModel):
    """Query parameter validation for get_staff_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStaffMembersIdQueryParams(BaseModel):
    """Query parameter validation for delete_staff_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
