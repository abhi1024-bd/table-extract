# -*- coding: utf-8 -*-
# dataclass for public.groups

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicGroups:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".groups_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    description: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    userId: Optional[int] = None  # type='INTEGER', nullable=True