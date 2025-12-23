# -*- coding: utf-8 -*-
# dataclass for public.photography_categories

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicPhotographyCategories:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".photography_categories_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    description: Optional[str] = None  # type='TEXT', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    photography_type_id: Optional[int] = None  # type='INTEGER', nullable=True
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'