# -*- coding: utf-8 -*-
# dataclass for public.premium_packages

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicPremiumPackages:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".premium_packages_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    type: Optional[str] = None  # type='VARCHAR(50)', nullable=False
    popular: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False