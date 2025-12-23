# -*- coding: utf-8 -*-
# dataclass for public.photography

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicPhotography:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".photography_id_seq\'::regclass)'
    title: Optional[str] = None  # type='VARCHAR(200)', nullable=False
    photography_type_id: Optional[int] = None  # type='INTEGER', nullable=False
    photography_category_id: Optional[int] = None  # type='INTEGER', nullable=False
    description: Optional[str] = None  # type='TEXT', nullable=True
    photographer_name: Optional[str] = None  # type='VARCHAR(100)', nullable=True
    city_name: Optional[str] = None  # type='VARCHAR(100)', nullable=True
    tags: Optional[str] = None  # type='ARRAY', nullable=True
    likes: Optional[int] = None  # type='INTEGER', nullable=True, default='0'
    thumbnails: Optional[dict] = None  # type='JSON', nullable=True
    images: Optional[dict] = None  # type='JSON', nullable=True
    status: Optional[str] = None  # type='VARCHAR(50)', nullable=True, default="'active'::character varying"
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'