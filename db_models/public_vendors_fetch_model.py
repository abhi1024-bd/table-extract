# -*- coding: utf-8 -*-
# dataclass for public.vendors_fetch

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVendorsFetch:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".vendors_fetch_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    type: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    city: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    rating: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True
    price: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True
    description: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'