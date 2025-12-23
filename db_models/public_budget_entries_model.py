# -*- coding: utf-8 -*-
# dataclass for public.budget_entries

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicBudgetEntries:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".budget_entries_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_type_id: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_subcategory_id: Optional[int] = None  # type='INTEGER', nullable=False
    estimated_budget: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default="'0'::double precision"
    final_cost: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default="'0'::double precision"
    paid_amount: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default="'0'::double precision"
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True