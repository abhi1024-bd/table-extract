# -*- coding: utf-8 -*-
# dataclass for public.checklists

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicChecklists:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".checklists_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    category: Optional[int] = None  # type='INTEGER', nullable=False
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    period: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    status: Optional[str] = None  # type='VARCHAR(9)', nullable=False, default="'pending'::checklist_status_enum"
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'