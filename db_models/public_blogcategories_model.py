# -*- coding: utf-8 -*-
# dataclass for public.blogcategories

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicBlogcategories:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".blogcategories_id_seq\'::regclass)'
    name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    slug: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    type: Optional[str] = None  # type='VARCHAR(18)', nullable=False, default="'browse_by_category'::enum_blogcategories_type"
    displayOrder: Optional[int] = None  # type='INTEGER', nullable=False, default='0'
    status: Optional[str] = None  # type='VARCHAR(8)', nullable=False, default="'active'::enum_blogcategories_status"
    searchCount: Optional[int] = None  # type='INTEGER', nullable=False, default='0'
    viewCount: Optional[int] = None  # type='INTEGER', nullable=False, default='0'
    description: Optional[str] = None  # type='TEXT', nullable=True
    createdDate: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updatedDate: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'