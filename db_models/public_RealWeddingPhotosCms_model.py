# -*- coding: utf-8 -*-
# dataclass for public.RealWeddingPhotosCms

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRealweddingphotoscms:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."RealWeddingPhotosCms_id_seq"\'::regclass)'
    icon: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    subtitle: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    btnName: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    redirectUrl: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    images: Optional[str] = None  # type='ARRAY', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'