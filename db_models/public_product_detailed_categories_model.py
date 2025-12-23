# -*- coding: utf-8 -*-
# dataclass for public.product_detailed_categories

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicProductDetailedCategories:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".product_detailed_categories_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    image: Optional[bytes] = None  # type='BYTEA', nullable=True
    image_type: Optional[str] = None  # type='VARCHAR(50)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'