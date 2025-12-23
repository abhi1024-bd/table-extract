# -*- coding: utf-8 -*-
# dataclass for public.vendor_subcategory_data

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicVendorSubcategoryData:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".vendor_subcategory_data_id_seq\'::regclass)'
    vendor_id: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_subcategory_id: Optional[int] = None  # type='INTEGER', nullable=False
    attributes: Optional[dict] = None  # type='JSONB', nullable=False
    media: Optional[dict] = None  # type='JSONB', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True, default='now()'
    status: Optional[str] = None  # type='VARCHAR(7)', nullable=False, default="'hide'::enum_vendor_subcategory_data_status"
    storefront_completion: Optional[int] = None  # type='INTEGER', nullable=False, default='0'
    is_embedded: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='false'
    embedding_error: Optional[str] = None  # type='TEXT', nullable=True