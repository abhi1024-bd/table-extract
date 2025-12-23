# -*- coding: utf-8 -*-
# dataclass for public.user_invite_cards

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicUserInviteCards:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".user_invite_cards_id_seq\'::regclass)'
    user_id: Optional[int] = None  # type='INTEGER', nullable=False
    template_card_id: Optional[str] = None  # type='UUID', nullable=False
    customized_data: Optional[dict] = None  # type='JSONB', nullable=False, default="'{}'::jsonb"
    card_status: Optional[str] = None  # type='VARCHAR(9)', nullable=False, default="'draft'::enum_user_invite_cards_card_status"
    share_url: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    is_downloaded: Optional[bool] = None  # type='BOOLEAN', nullable=True, default='false'
    download_count: Optional[int] = None  # type='INTEGER', nullable=True, default='0'
    view_count: Optional[int] = None  # type='INTEGER', nullable=True, default='0'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='CURRENT_TIMESTAMP'