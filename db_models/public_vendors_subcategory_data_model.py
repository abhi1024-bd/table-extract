# -*- coding: utf-8 -*-
# dataclass for public.vendors_subcategory_data

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVendorsSubcategoryData:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".vendors_subcategory_data_id_seq\'::regclass)'
    vendor_subcategory_id: Optional[int] = None  # type='INTEGER', nullable=False
    data: Optional[str] = None  # type='TEXT', nullable=True