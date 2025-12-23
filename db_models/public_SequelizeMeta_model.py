# -*- coding: utf-8 -*-
# dataclass for public.SequelizeMeta

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicSequelizemeta:
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False, pk=True