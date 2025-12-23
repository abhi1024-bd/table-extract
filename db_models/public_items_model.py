# -*- coding: utf-8 -*-
# dataclass for public.items

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicItems:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".items_id_seq\'::regclass)'
    category_id: Optional[int] = None  # type='INTEGER', nullable=False
    item_type: Optional[str] = None  # type='VARCHAR(50)', nullable=False
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    brand: Optional[str] = None  # type='VARCHAR(100)', nullable=True
    color: Optional[str] = None  # type='VARCHAR(50)', nullable=True
    image_url: Optional[str] = None  # type='TEXT', nullable=False
    price: Optional[float] = None  # type='NUMERIC(10, 2)', nullable=True
    description: Optional[str] = None  # type='TEXT', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'