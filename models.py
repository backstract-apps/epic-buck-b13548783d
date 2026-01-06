from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Clients(Base):
    __tablename__ = 'clients'
    id = Column(Integer, primary_key=True, autoincrement=True )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class StaffMembers(Base):
    __tablename__ = 'staff_members'
    id = Column(Integer, primary_key=True, autoincrement=True )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    commission_rate = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Items(Base):
    __tablename__ = 'items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    item_type = Column(String, primary_key=False )
    base_price = Column(Float, primary_key=False )
    stock_level = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Appointments(Base):
    __tablename__ = 'appointments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    client_id = Column(Integer, primary_key=False )
    staff_id = Column(Integer, primary_key=False )
    start_time_dt = Column(DateTime, primary_key=False )
    status = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class SaleLineItems(Base):
    __tablename__ = 'sale_line_items'
    id = Column(Integer, primary_key=True, autoincrement=True )
    appointment_id = Column(Integer, primary_key=False )
    item_id = Column(Integer, primary_key=False )
    quantity = Column(Integer, primary_key=False )
    unit_price_sold = Column(Float, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


