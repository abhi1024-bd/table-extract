from extensions import db



# In-memory caches
vendors_cache = {}
vendor_types_cache = {}
vendor_categories_cache = {}
user_interaction_cache = {}




def load_caches():
	from models.vendor import Vendor
	from models.vendor_type import VendorType
	from models.vendor_subcategory_data import VendorSubcategoryData
	
	# vendor types
	vts = db.session.query(VendorType).all()
	vendor_types_cache.clear()
	for vt in vts:
		vendor_types_cache[vt.id] = {"id": vt.id, "name": vt.name}

	# vendors + subcategory_data
	vendors_cache.clear()
	vendors = db.session.query(Vendor).options().all()
	for v in vendors:
		vendors_cache[v.id] = {
			"id": v.id,
			"businessName": v.businessName,
			"city": v.city,
			"vendor_type_id": v.vendor_type_id,
		}

	# vendor subcategory data — load separately
	vendor_categories_cache.clear()
	rows = db.session.query(VendorSubcategoryData).all()
	for r in rows:
		vendor_categories_cache.setdefault(r.vendor_id, []).append({
			"id": r.id,
			"vendor_subcategory_id": r.vendor_subcategory_id,
			"attributes": r.attributes,
			"media": r.media,
		})

	# user interactions left empty until runtime events populate it
	user_interaction_cache.clear()


# load at import
try:
	load_caches()
except Exception:
	# DB might not be ready at import time in some environments
	pass