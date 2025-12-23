# -*- coding: utf-8 -*-
# dataclass for public.home_hero_section

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicHomeHeroSection:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".home_hero_section_id_seq\'::regclass)'
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    subtitle: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    typewriter_words: Optional[dict] = None  # type='JSON', nullable=False, default="'[]'::json"
    description: Optional[str] = None  # type='TEXT', nullable=False
    carousel_images: Optional[dict] = None  # type='JSON', nullable=False, default="'[]'::json"
    is_active: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='true'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'