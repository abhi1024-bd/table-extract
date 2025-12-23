# -*- coding: utf-8 -*-
# dataclass for public.permissions

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicPermissions:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".permissions_id_seq\'::regclass)'
    key: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False