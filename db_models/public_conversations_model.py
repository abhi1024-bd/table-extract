# -*- coding: utf-8 -*-
# dataclass for public.conversations

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicConversations:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".conversations_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    vendorId: Optional[int] = None  # type='INTEGER', nullable=False
    requestId: Optional[int] = None  # type='INTEGER', nullable=True
    lastMessageAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    lastMessagePreview: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    userUnreadCount: Optional[int] = None  # type='INTEGER', nullable=True, default='0'
    vendorUnreadCount: Optional[int] = None  # type='INTEGER', nullable=True, default='0'
    isArchivedByUser: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    isArchivedByVendor: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True