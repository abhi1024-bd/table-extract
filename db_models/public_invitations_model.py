# -*- coding: utf-8 -*-
# dataclass for public.invitations

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicInvitations:
    id: Optional[int] = None  # type='BIGINT', nullable=False, pk=True, default='nextval(\'"public".invitations_id_seq\'::regclass)'
    userId: Optional[int] = None  # type='INTEGER', nullable=False
    guestId: Optional[int] = None  # type='BIGINT', nullable=False
    status: Optional[str] = None  # type='VARCHAR(8)', nullable=True, default="'sent'::enum_invitations_status"
    sentAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    respondedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'