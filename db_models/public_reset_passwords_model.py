# -*- coding: utf-8 -*-
# dataclass for public.reset_passwords

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicResetPasswords:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".reset_passwords_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    resetPasswordToken: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    resetPasswordExpires: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    isUsed: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False