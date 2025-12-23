# -*- coding: utf-8 -*-
# dataclass for public.RealWeddingPhotos

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRealweddingphotos:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."RealWeddingPhotos_id_seq"\'::regclass)'
    image: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    isDeleted: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False