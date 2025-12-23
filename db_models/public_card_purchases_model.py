# -*- coding: utf-8 -*-
# dataclass for public.card_purchases

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicCardPurchases:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    user_card_id: Optional[int] = None  # type='INTEGER', nullable=False
    amount: Optional[float] = None  # type='NUMERIC(10, 2)', nullable=False, default='299'
    payment_status: Optional[str] = None  # type='VARCHAR(9)', nullable=False, default="'pending'::enum_card_purchases_payment_status"
    transaction_id: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    payment_method: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    payment_gateway_response: Optional[dict] = None  # type='JSONB', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'