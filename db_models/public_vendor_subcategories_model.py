# -*- coding: utf-8 -*-
# dataclass for public.vendor_subcategories

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVendorSubcategories:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".vendor_subcategories_id_seq\'::regclass)'
    vendor_type_id: Optional[int] = None  # type='INTEGER', nullable=False
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    description: Optional[str] = None  # type='TEXT', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'