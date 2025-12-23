# -*- coding: utf-8 -*-
# dataclass for public.hero_sections

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicHeroSections:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".hero_sections_id_seq\'::regclass)'
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    subtitle: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    image: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    navbar_id: Optional[int] = None  # type='INTEGER', nullable=False
    is_deleted: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'