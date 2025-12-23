# -*- coding: utf-8 -*-
# dataclass for public.Roles

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRoles:
    id: Optional[int] = None  # type='BIGINT', nullable=False, pk=True, default='nextval(\'"public"."Roles_id_seq"\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False