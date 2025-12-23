# -*- coding: utf-8 -*-
# dataclass for public.new_checklists

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicNewChecklists:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".new_checklists_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_subcategory_id: Optional[int] = None  # type='INTEGER', nullable=False
    text: Optional[str] = None  # type='TEXT', nullable=False
    time_period: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    status: Optional[str] = None  # type='VARCHAR(9)', nullable=True, default="'pending'::enum_new_checklists_status"
    start_date: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    wedding_date: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    days_left: Optional[int] = None  # type='INTEGER', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'