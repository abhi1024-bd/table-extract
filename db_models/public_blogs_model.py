# -*- coding: utf-8 -*-
# dataclass for public.Blogs

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicBlogs:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public"."Blogs_id_seq"\'::regclass)'
    type: Optional[str] = None  # type='VARCHAR(4)', nullable=False
    heroTitle: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    heroSubtitle: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    postTitle: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    postCategory: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    postDescription: Optional[str] = None  # type='TEXT', nullable=True
    postTags: Optional[dict] = None  # type='JSON', nullable=True
    status: Optional[str] = None  # type='VARCHAR(9)', nullable=True, default='\'draft\'::"enum_Blogs_status"'
    images: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    createdAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    updatedAt: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True