# -*- coding: utf-8 -*-
# dataclass for public.categories

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicCategories:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".categories_id_seq\'::regclass)'
    budget_id: Optional[int] = None  # type='INTEGER', nullable=False
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'