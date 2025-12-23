# -*- coding: utf-8 -*-
# dataclass for public.wishlists

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicWishlists:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".wishlists_id_seq\'::regclass)'
    user_id: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_services_id: Optional[int] = None  # type='INTEGER', nullable=False
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'