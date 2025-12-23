# -*- coding: utf-8 -*-
# dataclass for public.user_interactions_test

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicUserInteractionsTest:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".user_interactions_test_id_seq\'::regclass)'
    user_id: Optional[int] = None  # type='INTEGER', nullable=True
    item_type: Optional[str] = None  # type='VARCHAR(50)', nullable=True
    item_id: Optional[int] = None  # type='INTEGER', nullable=True
    interaction_type: Optional[str] = None  # type='VARCHAR(20)', nullable=True
    timestamp: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True