# -*- coding: utf-8 -*-
# dataclass for public.navbars

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicNavbars:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".navbars_id_seq\'::regclass)'
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    url: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    type: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    is_deleted: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='false'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'