# -*- coding: utf-8 -*-
# dataclass for public.user_interactions

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicUserInteractions:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".user_interactions_id_seq\'::regclass)'
    user_id: Optional[int] = None  # type='INTEGER', nullable=False
    item_type: Optional[str] = None  # type='VARCHAR(50)', nullable=False
    item_id: Optional[int] = None  # type='INTEGER', nullable=False
    interaction_type: Optional[str] = None  # type='VARCHAR(20)', nullable=False
    timestamp: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'