# -*- coding: utf-8 -*-
# dataclass for public.real_wedding_cultures

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRealWeddingCultures:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".real_wedding_cultures_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    description: Optional[str] = None  # type='TEXT', nullable=True
    status: Optional[str] = None  # type='VARCHAR(8)', nullable=True, default="'active'::enum_real_wedding_cultures_status"
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'