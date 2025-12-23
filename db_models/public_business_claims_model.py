# -*- coding: utf-8 -*-
# dataclass for public.business_claims

from dataclasses import dataclass
from typing import Optional
import datetime


@dataclass
class PublicBusinessClaims:
    id: Optional[int] = None  # type='INTEGER', nullable=False, pk=True, default='nextval(\'"public".business_claims_id_seq\'::regclass)'
    business_name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    registered_address: Optional[str] = None  # type='TEXT', nullable=False
    phone_number: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    email_address: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    website: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    category: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    registration_number: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    claimant_full_name: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    claimant_role: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    claimant_mobile: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    claimant_email: Optional[str] = None  # type='VARCHAR(255)', nullable=False
    aadhar_card: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    pan_card: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    shop_license: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    udyam_certificate: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    gst_certificate: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    other_registration: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    address_proof: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    business_photo: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    business_description: Optional[str] = None  # type='TEXT', nullable=True
    facebook_link: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    instagram_link: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    linkedin_link: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    additional_documents: Optional[dict] = None  # type='JSONB', nullable=True
    contact_method: Optional[str] = None  # type='VARCHAR(255)', nullable=True
    agreed: Optional[bool] = None  # type='BOOLEAN', nullable=False, default='false'
    date_signed: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    status: Optional[str] = None  # type='VARCHAR(8)', nullable=False, default="'pending'::enum_business_claims_status"
    vendor_id: Optional[int] = None  # type='INTEGER', nullable=False
    vendor_subcategory_data_id: Optional[int] = None  # type='INTEGER', nullable=False
    rejection_reason: Optional[str] = None  # type='TEXT', nullable=True
    processed_by: Optional[int] = None  # type='INTEGER', nullable=True
    processed_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=True
    created_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False
    updated_at: Optional[datetime.datetime] = None  # type='TIMESTAMP', nullable=False