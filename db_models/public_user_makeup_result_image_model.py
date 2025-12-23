# -*- coding: utf-8 -*-
# dataclass for public.user_makeup_result_image

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicUserMakeupResultImage:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".user_makeup_result_image_id_seq\'::regclass)'
    result_image_id: Optional[int] = None  # type='INTEGER', nullable=False
    result_product_id: Optional[int] = None  # type='INTEGER', nullable=False
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='now()'