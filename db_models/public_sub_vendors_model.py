# -*- coding: utf-8 -*-
# dataclass for public.sub_vendors

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicSubVendors:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".sub_vendors_id_seq\'::regclass)'
    category_id: Optional[int] = None  # type='INTEGER', nullable=True
    status: Optional[str] = None  # type='VARCHAR(255)', nullable=False, default="'draft'::character varying"
    vendor_type: Optional[str] = None  # type='VARCHAR(255)', nullable=False, default="'vendor'::character varying"
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    slug: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    tagline: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    subtitle: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    description: Optional[str] = None  # type='TEXT', nullable=False
    email: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    rating: Optional[float] = None  # type='NUMERIC(2, 1)', nullable=False
    reviews_count: Optional[int] = None  # type='INTEGER', nullable=False, default='0'
    badges: Optional[dict] = None  # type='JSONB', nullable=False, default="'{}'::jsonb"
    media: Optional[dict] = None  # type='JSONB', nullable=False, default="'{}'::jsonb"
    contact: Optional[dict] = None  # type='JSONB', nullable=False, default="'{}'::jsonb"
    location: Optional[dict] = None  # type='JSONB', nullable=False, default="'{}'::jsonb"
    starting_price: Optional[float] = None  # type='NUMERIC(12, 2)', nullable=False
    price_unit: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    price_range: Optional[dict] = None  # type='JSONB', nullable=False, default="'{}'::jsonb"
    currency: Optional[str] = None  # type='VARCHAR(255)', nullable=False, default="'INR'::character varying"
    deals: Optional[dict] = None  # type='JSONB', nullable=False, default="'[]'::jsonb"
    packages: Optional[dict] = None  # type='JSONB', nullable=False, default="'[]'::jsonb"
    capacity_min: Optional[int] = None  # type='INTEGER', nullable=False
    capacity_max: Optional[int] = None  # type='INTEGER', nullable=False
    rooms: Optional[int] = None  # type='INTEGER', nullable=False
    car_parking: Optional[int] = None  # type='INTEGER', nullable=False
    hall_types_note: Optional[str] = None  # type='TEXT', nullable=False
    indoor_outdoor: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    alcohol_policy: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    dj_policy: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    catering_policy: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    deco_policy: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    timing_open: Optional[datetime.datetime] = None  # type='TIME', nullable=False
    timing_close: Optional[datetime.datetime] = None  # type='TIME', nullable=False
    timing_last_entry: Optional[datetime.datetime] = None  # type='TIME', nullable=False
    cancellation_policy: Optional[str] = None  # type='TEXT', nullable=False
    refund_policy: Optional[str] = None  # type='TEXT', nullable=False
    payment_terms: Optional[dict] = None  # type='JSONB', nullable=False, default="'{}'::jsonb"
    tnc: Optional[str] = None  # type='TEXT', nullable=False
    blackout_dates: Optional[str] = None  # type='ARRAY', nullable=False, default='ARRAY[]::timestamp with time zone[]'
    available_slots: Optional[dict] = None  # type='JSONB', nullable=False, default="'[]'::jsonb"
    primary_cta: Optional[str] = None  # type='VARCHAR(255)', nullable=False, default="'enquire'::character varying"
    cta_phone: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    cta_url: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    auto_reply: Optional[str] = None  # type='TEXT', nullable=False
    is_featured: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='false'
    within_24hr_available: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='false'
    is_feature_available: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='false'
    sort_weight: Optional[int] = None  # type='INTEGER', nullable=False, default='0'
    tags: Optional[str] = None  # type='ARRAY', nullable=False, default='(ARRAY[]::character varying[])::character varying(255)[]'
    owner_id: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    notes: Optional[str] = None  # type='TEXT', nullable=False
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    deleted_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    vendor_user_id: Optional[int] = None  # type='INTEGER', nullable=True