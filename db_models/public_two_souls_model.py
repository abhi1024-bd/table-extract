# -*- coding: utf-8 -*-
# dataclass for public.two_souls

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicTwoSouls:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".two_souls_id_seq\'::regclass)'
    category_id: Optional[int] = None  # type='INTEGER', nullable=False
    status: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    venue_type: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    slug: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    tagline: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    subtitle: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    description: Optional[str] = None  # type='TEXT', nullable=True
    rating: Optional[float] = None  # type='NUMERIC(2, 1)', nullable=True
    reviews_count: Optional[int] = None  # type='INTEGER', nullable=True
    badges: Optional[dict] = None  # type='JSONB', nullable=True
    media: Optional[dict] = None  # type='JSONB', nullable=True
    contact: Optional[dict] = None  # type='JSONB', nullable=True
    location: Optional[dict] = None  # type='JSONB', nullable=True
    starting_price: Optional[float] = None  # type='NUMERIC(12, 2)', nullable=True
    price_unit: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    price_range: Optional[dict] = None  # type='JSONB', nullable=True
    currency: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    deals: Optional[dict] = None  # type='JSONB', nullable=True
    packages: Optional[dict] = None  # type='JSONB', nullable=True
    capacity_min: Optional[int] = None  # type='INTEGER', nullable=True
    capacity_max: Optional[int] = None  # type='INTEGER', nullable=True
    rooms: Optional[int] = None  # type='INTEGER', nullable=True
    car_parking: Optional[int] = None  # type='INTEGER', nullable=True
    hall_types_note: Optional[str] = None  # type='TEXT', nullable=True
    indoor_outdoor: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    alcohol_policy: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    dj_policy: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    catering_policy: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    deco_policy: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    timing_open: Optional[datetime.datetime] = None  # type='TIME', nullable=True
    timing_close: Optional[datetime.datetime] = None  # type='TIME', nullable=True
    timing_last_entry: Optional[datetime.datetime] = None  # type='TIME', nullable=True
    cancellation_policy: Optional[str] = None  # type='TEXT', nullable=True
    refund_policy: Optional[str] = None  # type='TEXT', nullable=True
    payment_terms: Optional[dict] = None  # type='JSONB', nullable=True
    tnc: Optional[str] = None  # type='TEXT', nullable=True
    blackout_dates: Optional[str] = None  # type='ARRAY', nullable=True
    available_slots: Optional[dict] = None  # type='JSONB', nullable=True
    primary_cta: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    cta_phone: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    cta_url: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    auto_reply: Optional[str] = None  # type='TEXT', nullable=True
    is_featured: Optional[bool] = None  # type='BOOLEAN', nullable=True
    within_24hr_available: Optional[bool] = None  # type='BOOLEAN', nullable=True
    is_feature_available: Optional[bool] = None  # type='BOOLEAN', nullable=True
    sort_weight: Optional[int] = None  # type='INTEGER', nullable=True
    tags: Optional[str] = None  # type='ARRAY', nullable=True
    owner_id: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    notes: Optional[str] = None  # type='TEXT', nullable=True
    images: Optional[str] = None  # type='ARRAY', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    deleted_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True