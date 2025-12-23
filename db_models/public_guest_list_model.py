# -*- coding: utf-8 -*-
# dataclass for public.guest_list

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicGuestList:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".guest_list_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    email: Optional[str] = None  # type='VARCHAR(100)', nullable=True
    group: Optional[str] = None  # type='VARCHAR(50)', nullable=True
    status: Optional[str] = None  # type='VARCHAR(13)', nullable=False, default="'Pending'::guest_list_status_enum"
    type: Optional[str] = None  # type='VARCHAR(5)', nullable=False
    menu: Optional[str] = None  # type='VARCHAR(6)', nullable=False
    companions: Optional[int] = None  # type='INTEGER', nullable=False, default='0'
    seat_number: Optional[str] = None  # type='VARCHAR(20)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    groupId: Optional[int] = None  # type='INTEGER', nullable=True
    phone_number: Optional[str] = None  # type='VARCHAR(15)', nullable=True