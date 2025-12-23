# -*- coding: utf-8 -*-
# dataclass for public.einvite_cards

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicEinviteCards:
    id: Optional[str] = None  # type='UUID', nullable=False, pk=True
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    card_type: Optional[str] = None  # type='VARCHAR(15)', nullable=False
    thumbnail_url: Optional[str] = None  # type='TEXT', nullable=True
    background_url: Optional[str] = None  # type='TEXT', nullable=False
    editable_fields: Optional[dict] = None  # type='JSONB', nullable=False, default="'[]'::jsonb"
    is_active: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='true'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    is_template: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='true'
    owner_user_id: Optional[int] = None  # type='INTEGER', nullable=True
    original_template_id: Optional[str] = None  # type='UUID', nullable=True