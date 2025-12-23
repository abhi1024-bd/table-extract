# -*- coding: utf-8 -*-
# dataclass for public.two_soul_categories

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicTwoSoulCategories:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".two_soul_categories_id_seq\'::regclass)'
    type: Optional[str] = None  # type='VARCHAR(5)', nullable=False
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    slug: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'