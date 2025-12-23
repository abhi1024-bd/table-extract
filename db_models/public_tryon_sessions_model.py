# -*- coding: utf-8 -*-
# dataclass for public.tryon_sessions

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicTryonSessions:
    id: Optional[str] = None  # type='UUID', nullable=False, pk=True
    user_id: Optional[int] = None  # type='INTEGER', nullable=True
    item_id: Optional[int] = None  # type='INTEGER', nullable=True
    input_image_url: Optional[str] = None  # type='TEXT', nullable=False
    result_image_url: Optional[str] = None  # type='TEXT', nullable=True
    status: Optional[str] = None  # type='VARCHAR(20)', nullable=False
    error_message: Optional[str] = None  # type='TEXT', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    completed_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True