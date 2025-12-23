# -*- coding: utf-8 -*-
# dataclass for public.chat_history

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicChatHistory:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".chat_history_id_seq\'::regclass)'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    is_deleted: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    user_id: Optional[int] = None  # type='INTEGER', nullable=False
    session_id: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    user_message: Optional[str] = None  # type='TEXT', nullable=True
    bot_response: Optional[str] = None  # type='TEXT', nullable=True