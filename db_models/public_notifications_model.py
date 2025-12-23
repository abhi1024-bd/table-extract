# -*- coding: utf-8 -*-
# dataclass for public.notifications

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicNotifications:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".notifications_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    module: Optional[str] = None  # type='VARCHAR(50)', nullable=True, default="'general'::character varying"
    referenceId: Optional[int] = None  # type='INTEGER', nullable=True
    message: Optional[str] = None  # type='TEXT', nullable=False
    readStatus: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'