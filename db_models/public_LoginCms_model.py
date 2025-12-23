# -*- coding: utf-8 -*-
# dataclass for public.LoginCms

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicLogincms:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."LoginCms_id_seq"\'::regclass)'
    image: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    description: Optional[str] = None  # type='TEXT', nullable=True
    heading: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    subheading: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'