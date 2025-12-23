# -*- coding: utf-8 -*-
# dataclass for public.products

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicProducts:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".products_id_seq\'::regclass)'
    product_category: Optional[str] = None  # type='VARCHAR(8)', nullable=False
    product_detailed_category_id: Optional[int] = None  # type='INTEGER', nullable=False
    product_name: Optional[str] = None  # type='TEXT', nullable=False
    brand_name: Optional[str] = None  # type='TEXT', nullable=False
    price: Optional[float] = None  # type='NUMERIC(10, 2)', nullable=True
    product_real_image: Optional[bytes] = None  # type='BYTEA', nullable=False
    product_real_image_type: Optional[str] = None  # type='TEXT', nullable=False
    product_colors: Optional[str] = None  # type='ARRAY', nullable=True
    description: Optional[str] = None  # type='TEXT', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'