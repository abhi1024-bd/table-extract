# -*- coding: utf-8 -*-
# dataclass for public.role_permissions

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRolePermissions:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".role_permissions_id_seq\'::regclass)'
    role_id: Optional[int] = None  # type='INTEGER', nullable=False
    permission_id: Optional[int] = None  # type='INTEGER', nullable=False
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False