# -*- coding: utf-8 -*-
# dataclass for public.guests

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicGuests:
    id: Optional[int] = None  # type='BIGINT', nullable=False, pk=True, default='nextval(\'"public".guests_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    firstName: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    lastName: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    email: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    phone: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    rsvpStatus: Optional[str] = None  # type='VARCHAR(13)', nullable=True, default='\'pending\'::"enum_guests_rsvpStatus"'
    group: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    mealPreference: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    plusOneAllowed: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    plusOneName: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    notes: Optional[str] = None  # type='TEXT', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'