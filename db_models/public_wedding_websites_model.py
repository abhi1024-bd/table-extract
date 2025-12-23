# -*- coding: utf-8 -*-
# dataclass for public.wedding_websites

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicWeddingWebsites:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".wedding_websites_id_seq\'::regclass)'
    user_id: Optional[int] = None  # type='INTEGER', nullable=False
    template_id: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    website_url: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    slider_images: Optional[dict] = None  # type='JSONB', nullable=True, default="'[]'::jsonb"
    wedding_date: Optional[datetime.datetime] = None  # type='DATE', nullable=True
    bride_data: Optional[dict] = None  # type='JSONB', nullable=True, default="'{}'::jsonb"
    groom_data: Optional[dict] = None  # type='JSONB', nullable=True, default="'{}'::jsonb"
    love_story: Optional[dict] = None  # type='JSONB', nullable=True, default="'[]'::jsonb"
    wedding_party: Optional[dict] = None  # type='JSONB', nullable=True, default="'[]'::jsonb"
    when_where: Optional[dict] = None  # type='JSONB', nullable=True, default="'[]'::jsonb"
    gallery_images: Optional[dict] = None  # type='JSONB', nullable=True, default="'[]'::jsonb"
    is_published: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='false'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'