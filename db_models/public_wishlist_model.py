# -*- coding: utf-8 -*-
# dataclass for public.wishlist

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicWishlist:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".wishlist_id_seq\'::regclass)'
    user_id: Optional[int] = None  # type='INTEGER', nullable=False
    sub_vendor_id: Optional[int] = None  # type='INTEGER', nullable=False
    title: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    subtitle: Optional[str] = None  # type='VARCHAR(150)', nullable=True
    status: Optional[str] = None  # type='VARCHAR(30)', nullable=False, default="'Evaluating'::character varying"
    rating: Optional[int] = None  # type='INTEGER', nullable=True, default='0'
    pricing: Optional[str] = None  # type='VARCHAR(50)', nullable=True
    phone: Optional[str] = None  # type='VARCHAR(20)', nullable=True
    note: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'