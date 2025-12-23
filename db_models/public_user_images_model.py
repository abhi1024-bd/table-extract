# -*- coding: utf-8 -*-
# dataclass for public.user_images

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicUserImages:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".user_images_id_seq\'::regclass)'
    filename: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    content_type: Optional[str] = None  # type='VARCHAR(100)', nullable=False
    size_bytes: Optional[int] = None  # type='INTEGER', nullable=False
    data: Optional[bytes] = None  # type='BYTEA', nullable=False
    image_type: Optional[str] = None  # type='VARCHAR(8)', nullable=False
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'