# -*- coding: utf-8 -*-
# dataclass for public.einvite

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicEinvite:
    id: Optional[int] = None  # type='BIGINT', nullable=False, pk=True, default='nextval(\'"public".einvite_id_seq\'::regclass)'
    name: Optional[str] = None  # type='TEXT', nullable=False
    card_type: Optional[str] = None  # type='TEXT', nullable=False, default="'Wedding E-Invitations'::text"
    thumbnail_url: Optional[str] = None  # type='TEXT', nullable=True
    background_url: Optional[str] = None  # type='TEXT', nullable=True
    label: Optional[str] = None  # type='TEXT', nullable=False
    default_text: Optional[str] = None  # type='TEXT', nullable=False
    x: Optional[int] = None  # type='INTEGER', nullable=False
    y: Optional[int] = None  # type='INTEGER', nullable=False
    font_size: Optional[int] = None  # type='INTEGER', nullable=False
    color: Optional[str] = None  # type='VARCHAR(9)', nullable=False, default="'#000000'::character varying"
    font_family: Optional[str] = None  # type='TEXT', nullable=False, default="'Arial'::text"
    position: Optional[int] = None  # type='INTEGER', nullable=False, default='0'
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    deleted_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True