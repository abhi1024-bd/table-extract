# -*- coding: utf-8 -*-
# dataclass for public.blogdtails

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicBlogdtails:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".blogdtails_id_seq\'::regclass)'
    title: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    description: Optional[str] = None  # type='TEXT', nullable=True
    images: Optional[str] = None  # type='TEXT', nullable=True
    author: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    authorImage: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    category: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    tags: Optional[str] = None  # type='TEXT', nullable=True
    status: Optional[str] = None  # type='VARCHAR(255)', nullable=True, default="'Published'::character varying"
    readTime: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    views: Optional[int] = None  # type='INTEGER', nullable=True, default='0'
    likes: Optional[int] = None  # type='INTEGER', nullable=True, default='0'
    createdDate: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    updatedDate: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False, default='CURRENT_TIMESTAMP'
    shortDescription: Optional[str] = None  # type='TEXT', nullable=True
    fullDescription: Optional[str] = None  # type='TEXT', nullable=True
    categoryId: Optional[int] = None  # type='INTEGER', nullable=True
    searchCount: Optional[int] = None  # type='INTEGER', nullable=False, default='0'