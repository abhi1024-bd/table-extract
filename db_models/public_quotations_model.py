# -*- coding: utf-8 -*-
# dataclass for public.quotations

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicQuotations:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".quotations_id_seq\'::regclass)'
    requestId: Optional[int] = None  # type='INTEGER', nullable=True
    userId: Optional[int] = None  # type='INTEGER', nullable=True
    vendorId: Optional[int] = None  # type='INTEGER', nullable=True
    venueId: Optional[int] = None  # type='INTEGER', nullable=True
    items: Optional[dict] = None  # type='JSONB', nullable=False
    total: Optional[float] = None  # type='NUMERIC', nullable=False
    status: Optional[str] = None  # type='VARCHAR(8)', nullable=True, default="'sent'::enum_quotations_status"
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'