# -*- coding: utf-8 -*-
# dataclass for public.subcategories

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicSubcategories:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".subcategories_id_seq\'::regclass)'
    category_id: Optional[int] = None  # type='INTEGER', nullable=False
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    estimated: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default="'0'::double precision"
    final: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default="'0'::double precision"
    paid: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default="'0'::double precision"
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'