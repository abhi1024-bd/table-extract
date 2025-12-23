# -*- coding: utf-8 -*-
# dataclass for public.admin_users

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicAdminUsers:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".admin_users_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    mobile: Optional[str] = None  # type='VARCHAR(20)', nullable=True
    email: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    password: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    role_id: Optional[int] = None  # type='INTEGER', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False