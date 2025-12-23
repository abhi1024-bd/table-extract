# -*- coding: utf-8 -*-
# dataclass for public.EinviteBanners

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicEinvitebanners:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."EinviteBanners_id_seq"\'::regclass)'
    bgImage: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    logo: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    mainImage: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    description: Optional[str] = None  # type='TEXT', nullable=True
    heading: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    subheading: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    btnName: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    btnRedirect: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'