# -*- coding: utf-8 -*-
# dataclass for public.reviews

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicReviews:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".reviews_id_seq\'::regclass)'
    user_id: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_id: Optional[int] = None  # type='INTEGER', nullable=False
    rating_quality: Optional[int] = None  # type='INTEGER', nullable=False
    rating_responsiveness: Optional[int] = None  # type='INTEGER', nullable=False
    rating_professionalism: Optional[int] = None  # type='INTEGER', nullable=False
    rating_value: Optional[int] = None  # type='INTEGER', nullable=False
    rating_flexibility: Optional[int] = None  # type='INTEGER', nullable=False
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    comment: Optional[str] = None  # type='TEXT', nullable=True
    happywedz_helped: Optional[bool] = None  # type='BOOLEAN', nullable=True
    guest_count: Optional[int] = None  # type='INTEGER', nullable=True
    spent: Optional[int] = None  # type='INTEGER', nullable=True
    media: Optional[dict] = None  # type='JSON', nullable=True, default="'[]'::json"
    vendor_reply: Optional[str] = None  # type='TEXT', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    vendor_subcategory_data_id: Optional[int] = None  # type='INTEGER', nullable=False