# -*- coding: utf-8 -*-
# dataclass for public.vendor_inbox

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVendorInbox:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".vendor_inbox_id_seq\'::regclass)'
    vendor_id: Optional[int] = None  # type='INTEGER', nullable=False
    request_id: Optional[int] = None  # type='INTEGER', nullable=False
    is_read: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    is_archived: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False