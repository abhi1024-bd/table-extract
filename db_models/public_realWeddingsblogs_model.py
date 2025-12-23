# -*- coding: utf-8 -*-
# dataclass for public.realWeddingsblogs

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRealweddingsblogs:
    id: Optional[str] = None  # type='UUID', nullable=False, pk=True
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    slug: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    date: Optional[datetime.datetime] = None  # type='DATE', nullable=False
    city: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    venues: Optional[str] = None  # type='ARRAY', nullable=True
    bride: Optional[dict] = None  # type='JSONB', nullable=True
    groom: Optional[dict] = None  # type='JSONB', nullable=True
    story: Optional[str] = None  # type='TEXT', nullable=True
    events: Optional[dict] = None  # type='JSONB', nullable=True
    vendors: Optional[dict] = None  # type='JSONB', nullable=True
    gallery: Optional[dict] = None  # type='JSONB', nullable=True
    highlights: Optional[dict] = None  # type='JSONB', nullable=True
    credits: Optional[dict] = None  # type='JSONB', nullable=True
    status: Optional[str] = None  # type='VARCHAR(16)', nullable=True, default='\'Draft\'::"enum_realWeddingsblogs_status"'
    featured: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    images: Optional[str] = None  # type='ARRAY', nullable=True
    createdBy: Optional[str] = None  # type='UUID', nullable=False
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'