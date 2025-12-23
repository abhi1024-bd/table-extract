# -*- coding: utf-8 -*-
# dataclass for public.chat_sessions

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicChatSessions:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".chat_sessions_id_seq\'::regclass)'
    user_id: Optional[int] = None  # type='INTEGER', nullable=False
    session_id: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=True, default="'New Chat'::character varying"
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    is_deleted: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'