from sqlalchemy import text
from extensions import db



def vendor_fetch_sql(page=1, per_page=20, city=None, vendor_type_id=None, vendor_type_name=None,
					 vendor_subcategory_id=None, q=None, sort_by=None, group_by_type=False):
	filters = []
	params = {"limit": per_page, "offset": (page - 1) * per_page}

	if city:
		filters.append("v.city ILIKE :city")
		params["city"] = f"%{city}%"
	if vendor_type_id:
		filters.append("v.vendor_type_id = :vendor_type_id")
		params["vendor_type_id"] = vendor_type_id
	if vendor_type_name:
		filters.append("vt.name ILIKE :vendor_type_name")
		params["vendor_type_name"] = vendor_type_name
	if vendor_subcategory_id:
		filters.append("vsd.vendor_subcategory_id = :vendor_subcategory_id")
		params["vendor_subcategory_id"] = vendor_subcategory_id
	if q:
		filters.append("(v.businessName ILIKE :q OR v.email ILIKE :q OR v.phone ILIKE :q)")
		params["q"] = f"%{q}%"

	where_clause = " AND ".join(filters) if filters else "TRUE"

	sql = f"""
	SELECT v.id, v.businessName, v.email, v.phone, v.city,
	json_build_object('id', vt.id, 'name', vt.name) AS vendor_type,
	COALESCE(json_agg(DISTINCT jsonb_build_object(
	'id', vsd.id,
	'vendor_subcategory_id', vsd.vendor_subcategory_id,
	'name', vsc.name,
	'attributes', vsd.attributes,
	'media', COALESCE(vsd.media, (CASE WHEN (vsd.attributes->>'Portfolio') IS NOT NULL THEN (string_to_array(vsd.attributes->>'Portfolio','|'))::jsonb ELSE '[]'::jsonb END))
	)) FILTER (WHERE vsd.id IS NOT NULL), '[]') AS subcategories
	FROM vendors v
	LEFT JOIN vendor_type vt ON vt.id = v.vendor_type_id
	LEFT JOIN vendor_subcategory_data vsd ON vsd.vendor_id = v.id
	LEFT JOIN vendor_subcategories vsc ON vsc.id = vsd.vendor_subcategory_id
	WHERE {where_clause}
	GROUP BY v.id, vt.id, vt.name
	ORDER BY {"v.businessName" if sort_by == "name" else "v.city" if sort_by == "city" else "v.id"}
	LIMIT :limit OFFSET :offset
	"""

	count_sql = f"SELECT count(DISTINCT v.id) FROM vendors v LEFT JOIN vendor_type vt ON vt.id = v.vendor_type_id WHERE {where_clause}"

	with db.engine.connect() as conn:
		rows = conn.execute(text(sql), params).fetchall()
		total = conn.execute(text(count_sql), params).scalar()

	data = []
	for r in rows:
		data.append({
			"id": r["id"],
			"businessName": r["businessName"],
			"email": r["email"],
			"phone": r["phone"],
			"city": r["city"],
			"vendor_type": r["vendor_type"],
			"subcategories": r["subcategories"],
		})

	if group_by_type:
		grouped = {}
		for it in data:
			vt_name = it["vendor_type"]["name"] if it.get("vendor_type") else "Unknown"
			grouped.setdefault(vt_name, []).append(it)
		return {"data": grouped, "meta": {"page": page, "per_page": per_page, "total": total}}

	return {"data": data, "meta": {"page": page, "per_page": per_page, "total": total}}