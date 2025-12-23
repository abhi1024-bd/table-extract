# -*- coding: utf-8 -*-
# dataclass for public.vendor_type

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVendorType:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".vendor_type_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(150)', nullable=False