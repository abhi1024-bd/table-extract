# -*- coding: utf-8 -*-
# dataclass for public.messages

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicMessages:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".messages_id_seq\'::regclass)'
    senderId: Optional[int] = None  # type='INTEGER', nullable=False
    receiverId: Optional[int] = None  # type='INTEGER', nullable=False
    module: Optional[str] = None  # type='VARCHAR(50)', nullable=True, default="'general'::character varying"
    referenceId: Optional[int] = None  # type='INTEGER', nullable=True
    message: Optional[str] = None  # type='TEXT', nullable=False
    read_status: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    conversationId: Optional[int] = None  # type='INTEGER', nullable=True
    senderType: Optional[str] = None  # type='VARCHAR(20)', nullable=False, default="'user'::character varying"
    isRead: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    readAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    receiverType: Optional[str] = None  # type='VARCHAR(10)', nullable=False