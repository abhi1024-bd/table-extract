from extensions import db

from sqlalchemy import Column, Integer, String, Enum
from sqlalchemy.dialects.postgresql import JSONB
import enum


class UserRole(enum.Enum):
    admin = "admin"
    vendor = "vendor"
    customer = "customer"


class User(db.Model):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    phone = Column(String)
    role = Column(Enum(UserRole), default=UserRole.customer)
    wedding_venue = Column(String)
    city = Column(String)
    meta = Column(JSONB, nullable=True)

    def __repr__(self):
        return f"<User {self.id} {self.email}>"
