# -*- coding: utf-8 -*-
# dataclass for public.heroes

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicHeroes:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".heroes_id_seq\'::regclass)'
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    sub_title: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    description: Optional[str] = None  # type='TEXT', nullable=True
    image: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    cta_text: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    cta_link: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    data: Optional[dict] = None  # type='JSONB', nullable=True
    isDeleted: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False