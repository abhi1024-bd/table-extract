# -*- coding: utf-8 -*-
# dataclass for public.payments

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicPayments:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".payments_id_seq\'::regclass)'
    leadId: Optional[int] = None  # type='INTEGER', nullable=False
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    vendorId: Optional[int] = None  # type='INTEGER', nullable=False
    amount: Optional[int] = None  # type='INTEGER', nullable=False
    status: Optional[str] = None  # type='VARCHAR(7)', nullable=True, default="'created'::enum_payments_status"
    razorpayOrderId: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    razorpayPaymentId: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False