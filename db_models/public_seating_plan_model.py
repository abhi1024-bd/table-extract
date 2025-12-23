# -*- coding: utf-8 -*-
# dataclass for public.seating_plan

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicSeatingPlan:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".seating_plan_id_seq\'::regclass)'
    guest_id: Optional[int] = None  # type='INTEGER', nullable=False
    table_number: Optional[int] = None  # type='INTEGER', nullable=True
    seat_number: Optional[int] = None  # type='INTEGER', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'