# -*- coding: utf-8 -*-
# dataclass for public.venues_fetch

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVenuesFetch:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".venues_fetch_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    city: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    capacity: Optional[int] = None  # type='INTEGER', nullable=True
    price: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True
    rating: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True
    type: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    description: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'