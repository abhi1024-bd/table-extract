# -*- coding: utf-8 -*-
# dataclass for public.vendors

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVendors:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".vendors_id_seq\'::regclass)'
    businessName: Optional[str] = None  # type='TEXT', nullable=False
    email: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    phone: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    city: Optional[str] = None  # type='TEXT', nullable=False
    vendor_type_id: Optional[int] = None  # type='INTEGER', nullable=False
    password: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    firstName: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    lastName: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    profileImage: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    years_in_business: Optional[int] = None  # type='INTEGER', nullable=True
    state: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    zip: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    website: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    facebook_link: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    instagram_link: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    profile_completed: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    status: Optional[str] = None  # type='VARCHAR(8)', nullable=True, default="'pending'::enum_vendors_status"
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    passwordResetToken: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    passwordResetExpires: Optional[int] = None  # type='BIGINT', nullable=True
    vendor_subcategory_id: Optional[int] = None  # type='INTEGER', nullable=True
    profileViews: Optional[int] = None  # type='INTEGER', nullable=False, default='0'
    lastActiveAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    review_notifications: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='true'