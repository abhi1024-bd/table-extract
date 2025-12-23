# -*- coding: utf-8 -*-
# dataclass for public.users

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicUsers:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".users_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    email: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    password: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    phone: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    role: Optional[str] = None  # type='VARCHAR(6)', nullable=True, default="'user'::enum_users_role"
    wedding_venue: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    country: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    city: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    wedding_date: Optional[datetime.datetime] = None  # type='DATE', nullable=True
    google_id: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    otp: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    otp_expire: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    profile_image: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    cover_image: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    password_reset_token: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    password_reset_expires: Optional[int] = None  # type='BIGINT', nullable=True
    lastActiveAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    wishlist_asked_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    show_wishlist_by_default: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='true'