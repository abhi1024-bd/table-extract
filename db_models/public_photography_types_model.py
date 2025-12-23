# -*- coding: utf-8 -*-
# dataclass for public.photography_types

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicPhotographyTypes:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".photography_types_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    description: Optional[str] = None  # type='TEXT', nullable=True
    hero_image: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'