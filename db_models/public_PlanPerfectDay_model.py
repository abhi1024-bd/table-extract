# -*- coding: utf-8 -*-
# dataclass for public.PlanPerfectDay

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicPlanperfectday:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."PlanPerfectDay_id_seq"\'::regclass)'
    data: Optional[dict] = None  # type='JSON', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    img: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    desc: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    isDeleted: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='false'