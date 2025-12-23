# -*- coding: utf-8 -*-
# dataclass for public.ContactForms

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicContactforms:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."ContactForms_id_seq"\'::regclass)'
    firstName: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    lastName: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    email: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    phone: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    message: Optional[str] = None  # type='TEXT', nullable=False
    status: Optional[str] = None  # type='VARCHAR(9)', nullable=True, default='\'pending\'::"enum_ContactForms_status"'
    adminReply: Optional[str] = None  # type='TEXT', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True