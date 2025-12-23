# -*- coding: utf-8 -*-
# dataclass for public.vendors_categories

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVendorsCategories:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".vendors_categories_id_seq\'::regclass)'
    section: Optional[str] = None  # type='VARCHAR(7)', nullable=False
    image: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    category: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'