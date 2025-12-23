# -*- coding: utf-8 -*-
# dataclass for public.Admins

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicAdmins:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."Admins_id_seq"\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    email: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    password: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    role: Optional[str] = None  # type='VARCHAR(5)', nullable=True, default='\'admin\'::"enum_Admins_role"'
    status: Optional[str] = None  # type='VARCHAR(6)', nullable=True, default='\'active\'::"enum_Admins_status"'
    otp: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    otpExpiresAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    googleId: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False