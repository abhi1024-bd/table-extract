# -*- coding: utf-8 -*-
# dataclass for public.user_vendor_budgets

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicUserVendorBudgets:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".user_vendor_budgets_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_type_id: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_subcategory_id: Optional[int] = None  # type='INTEGER', nullable=False
    estimated_budget: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True
    final_cost: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True
    paid_amount: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'