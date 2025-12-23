# -*- coding: utf-8 -*-
# dataclass for public.WhatCouplesSays

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicWhatcouplessays:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."WhatCouplesSays_id_seq"\'::regclass)'
    heading: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    subHeading: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    mainImage: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False