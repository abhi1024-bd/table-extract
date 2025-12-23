# -*- coding: utf-8 -*-
# dataclass for public.demo

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicDemo:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".demo_id_seq\'::regclass)'
    vendorName: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    userName: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    email: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    phone: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    eventDate: Optional[datetime.datetime] = None  # type='DATE', nullable=True
    message: Optional[str] = None  # type='TEXT', nullable=True
    status: Optional[str] = None  # type='VARCHAR(8)', nullable=False, default="'pending'::enum_demo_status"
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'