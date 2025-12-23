# -*- coding: utf-8 -*-
# dataclass for public.WhatCouplesSaysSections

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicWhatcouplessayssections:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."WhatCouplesSaysSections_id_seq"\'::regclass)'
    mainId: Optional[int] = None  # type='INTEGER', nullable=True
    img: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    stars: Optional[int] = None  # type='INTEGER', nullable=True
    description: Optional[str] = None  # type='TEXT', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False