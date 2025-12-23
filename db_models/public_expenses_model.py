# -*- coding: utf-8 -*-
# dataclass for public.expenses

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicExpenses:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".expenses_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    categoryId: Optional[int] = None  # type='INTEGER', nullable=False
    subcategoryId: Optional[int] = None  # type='INTEGER', nullable=False
    estimatedBudget: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default="'0'::double precision"
    finalCost: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default="'0'::double precision"
    paid: Optional[float] = None  # type='DOUBLE PRECISION', nullable=True, default="'0'::double precision"
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True