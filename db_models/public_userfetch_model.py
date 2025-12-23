# -*- coding: utf-8 -*-
# dataclass for public.userfetch

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicUserfetch:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".userfetch_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=True
    email: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    password: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    city: Optional[str] = None  # type='VARCHAR(100)', nullable=True
    overall_budget: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default='0'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'