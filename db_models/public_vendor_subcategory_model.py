# -*- coding: utf-8 -*-
# dataclass for public.vendor_subcategory

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVendorSubcategory:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".vendor_subcategory_id_seq\'::regclass)'
    vendor_type_id: Optional[int] = None  # type='INTEGER', nullable=False
    name: Optional[str] = None  # type='VARCHAR(150)', nullable=False