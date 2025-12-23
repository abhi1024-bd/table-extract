# -*- coding: utf-8 -*-
# dataclass for public.venues_categories

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVenuesCategories:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".venues_categories_id_seq\'::regclass)'
    section: Optional[str] = None  # type='VARCHAR(6)', nullable=False
    category: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    image: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'