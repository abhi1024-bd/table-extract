# -*- coding: utf-8 -*-
# dataclass for public.budgets

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicBudgets:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".budgets_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_type_id: Optional[int] = None  # type='INTEGER', nullable=False, comment='Main Category (e.g. Photography)'
    vendor_subcategory_id: Optional[int] = None  # type='INTEGER', nullable=False, comment='Sub Category (e.g. Bridal Photography)'
    estimated_budget: Optional[float] = None  # type='DOUBLE PRECISION', nullable=False
    final_cost: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True
    paid_amount: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'