# -*- coding: utf-8 -*-
# dataclass for public.RequestReplies

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRequestreplies:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."RequestReplies_id_seq"\'::regclass)'
    requestId: Optional[int] = None  # type='INTEGER', nullable=True
    senderId: Optional[int] = None  # type='INTEGER', nullable=True
    type: Optional[str] = None  # type='VARCHAR(9)', nullable=True, default='\'message\'::"enum_RequestReplies_type"'
    message: Optional[str] = None  # type='TEXT', nullable=True
    quotation: Optional[dict] = None  # type='JSONB', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True