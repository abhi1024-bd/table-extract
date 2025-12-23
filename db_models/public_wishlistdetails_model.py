# -*- coding: utf-8 -*-
# dataclass for public.wishlistdetails

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicWishlistdetails:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".wishlistdetails_id_seq\'::regclass)'
    user_id: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_subcategory_id: Optional[int] = None  # type='INTEGER', nullable=False
    note: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    pricing: Optional[str] = None  # type='VARCHAR(50)', nullable=True
    status: Optional[str] = None  # type='VARCHAR(10)', nullable=True, default="'Evaluating'::enum_wishlistdetails_status"
    rating: Optional[int] = None  # type='INTEGER', nullable=True, default='0'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'