# -*- coding: utf-8 -*-
# dataclass for public.Bookings

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicBookings:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."Bookings_id_seq"\'::regclass)'
    requestId: Optional[int] = None  # type='INTEGER', nullable=True
    userId: Optional[int] = None  # type='INTEGER', nullable=True
    vendorId: Optional[int] = None  # type='INTEGER', nullable=True
    plan: Optional[dict] = None  # type='JSONB', nullable=True
    paymentStatus: Optional[str] = None  # type='VARCHAR(7)', nullable=True, default='\'pending\'::"enum_Bookings_paymentStatus"'
    bookingStatus: Optional[str] = None  # type='VARCHAR(9)', nullable=True, default='\'confirmed\'::"enum_Bookings_bookingStatus"'
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True