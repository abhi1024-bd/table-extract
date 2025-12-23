# -*- coding: utf-8 -*-
# dataclass for public.faqs

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicFaqs:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".faqs_id_seq\'::regclass)'
    data: Optional[dict] = None  # type='JSON', nullable=True
    created_at: Optional[datetime.datetime] = None  # db_name=' created_at', type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # db_name='  updated_at', type='TIMESTAMP', nullable=False, default='now()'
    question: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    answer: Optional[str] = None  # type='TEXT', nullable=True
    is_deleted: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='false'
    navbar_id: Optional[int] = None  # type='INTEGER', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'