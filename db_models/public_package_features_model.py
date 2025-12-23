# -*- coding: utf-8 -*-
# dataclass for public.package_features

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicPackageFeatures:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".package_features_id_seq\'::regclass)'
    package_id: Optional[int] = None  # type='INTEGER', nullable=False
    feature: Optional[str] = None  # type='TEXT', nullable=False
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False