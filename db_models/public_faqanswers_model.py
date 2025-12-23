# -*- coding: utf-8 -*-
# dataclass for public.faqanswers

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicFaqanswers:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".faqanswers_id_seq\'::regclass)'
    vendor_id: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_type_id: Optional[int] = None  # type='INTEGER', nullable=False
    faq_question_id: Optional[int] = None  # type='INTEGER', nullable=False
    answer: Optional[dict] = None  # type='JSONB', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'