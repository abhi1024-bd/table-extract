# -*- coding: utf-8 -*-
# dataclass for public.real_wedding_details

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRealWeddingDetails:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".real_wedding_details_id_seq\'::regclass)'
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    slug: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    wedding_date: Optional[datetime.datetime] = None  # type='DATE', nullable=True
    city: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    venues: Optional[dict] = None  # type='JSONB', nullable=True
    bride_name: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    bride_bio: Optional[str] = None  # type='TEXT', nullable=True
    groom_name: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    groom_bio: Optional[str] = None  # type='TEXT', nullable=True
    story: Optional[str] = None  # type='TEXT', nullable=True
    events: Optional[dict] = None  # type='JSONB', nullable=True
    vendors: Optional[dict] = None  # type='JSONB', nullable=True
    cover_photo: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    highlight_photos: Optional[dict] = None  # type='JSONB', nullable=True
    all_photos: Optional[dict] = None  # type='JSONB', nullable=True
    themes: Optional[dict] = None  # type='JSONB', nullable=True
    bride_outfit: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    groom_outfit: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    special_moments: Optional[str] = None  # type='TEXT', nullable=True
    photographer: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    makeup: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    decor: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    additional_credits: Optional[dict] = None  # type='JSONB', nullable=True
    status: Optional[str] = None  # type='VARCHAR(9)', nullable=True, default="'pending'::enum_real_wedding_details_status"
    featured: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    user_id: Optional[int] = None  # type='INTEGER', nullable=True
    user_email: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    cultures: Optional[dict] = None  # type='JSONB', nullable=True