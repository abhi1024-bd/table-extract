# -*- coding: utf-8 -*-
# dataclass for public.product_category

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicProductCategory:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".product_category_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(50)', nullable=False