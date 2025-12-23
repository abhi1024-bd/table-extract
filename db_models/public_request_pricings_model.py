# -*- coding: utf-8 -*-
# dataclass for public.request_pricings

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicRequestPricings:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".request_pricings_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    vendorId: Optional[int] = None  # type='INTEGER', nullable=False
    firstName: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    lastName: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    email: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    phone: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    eventDate: Optional[datetime.datetime] = None  # type='DATE', nullable=True
    message: Optional[str] = None  # type='TEXT', nullable=True
    quote: Optional[dict] = None  # type='JSONB', nullable=True
    planType: Optional[str] = None  # type='VARCHAR(7)', nullable=False, default='\'free\'::"enum_request_pricings_planType"'
    status: Optional[str] = None  # type='VARCHAR(13)', nullable=False, default="'pending'::enum_request_pricings_status"
    paymentStatus: Optional[str] = None  # type='VARCHAR(7)', nullable=False, default='\'pending\'::"enum_request_pricings_paymentStatus"'
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True