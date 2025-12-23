from extensions import db

from services.vendor_fetch import vendor_fetch


def venue_fetch(page=1, per_page=20, city=None, q=None, sort_by=None, group_by_type=False):
	from models.vendor_type import VendorType
	
	vt = db.session.query(VendorType).filter(VendorType.name.ilike("Venues")).first()
	if not vt:
		vt = db.session.query(VendorType).filter(VendorType.name.ilike("Venue")).first()
	if not vt:
		return {"data": [], "meta": {"page": page, "per_page": per_page, "total": 0}}
	return vendor_fetch(page=page, per_page=per_page, city=city, vendor_type_id=vt.id, q=q, sort_by=sort_by, group_by_type=group_by_type)