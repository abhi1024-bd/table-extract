# -*- coding: utf-8 -*-
# dataclass for public.realweddings

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRealweddings:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".realweddings_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    slug: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    date: Optional[datetime.datetime] = None  # type='DATE', nullable=False
    city: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    venues: Optional[dict] = None  # type='JSON', nullable=True
    bride: Optional[dict] = None  # type='JSON', nullable=True
    groom: Optional[dict] = None  # type='JSON', nullable=True
    story: Optional[str] = None  # type='TEXT', nullable=True
    events: Optional[dict] = None  # type='JSON', nullable=True
    vendors: Optional[dict] = None  # type='JSON', nullable=True
    gallery: Optional[dict] = None  # type='JSON', nullable=True
    highlights: Optional[dict] = None  # type='JSON', nullable=True
    credits: Optional[dict] = None  # type='JSON', nullable=True
    featured: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    status: Optional[str] = None  # type='VARCHAR(9)', nullable=True, default="'pending'::enum_realweddings_status"
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False