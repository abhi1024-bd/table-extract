# services/vendor_utils.py
def _normalize_media_from_attributes(attrs):
    if isinstance(attrs, dict):
        return attrs.get("media", [])
    return []


def _merge_media(subcat_media, attr_media):
    return (subcat_media or []) + (attr_media or [])


def vendor_to_dict(vendor):
    # vendor_type may be joined already
    vendor_type = {"id": vendor.vendor_type.id, "name": vendor.vendor_type.name} if getattr(vendor, "vendor_type", None) else None

    subcats_out = []
    for sd in getattr(vendor, "subcategory_data", []) or []:
        attrs = sd.attributes or {}
        attr_media = _normalize_media_from_attributes(attrs)
        subcat_media = sd.media or []
        merged_media = _merge_media(subcat_media, attr_media)
        subcats_out.append({
            "id": sd.id,
            "vendor_subcategory_id": sd.vendor_subcategory_id,
            "name": getattr(getattr(sd, "subcategory", None), "name", None),
            "attributes": attrs,
            "media": merged_media,
        })

    return {
        "id": vendor.id,
        "businessName": vendor.businessName,   # mapped attribute
        "email": vendor.email,
        "phone": vendor.phone,
        "city": vendor.city,
        "vendor_type": vendor_type,
        "subcategories": subcats_out,
    }
