# api/vendors.py  (or wherever your route lives)
from flask import Blueprint, request, jsonify
from extensions import db                 # <-- your Flask-SQLAlchemy instance
from services.vendor_fetch import vendor_fetch

vendors_bp = Blueprint("vendors", __name__, url_prefix="/api")

@vendors_bp.route("/vendors")
def get_vendors():
    page = int(request.args.get("page", 1))
    per_page = int(request.args.get("per_page", 20))
    city = request.args.get("city")
    q = request.args.get("q")
    vendor_type_name = request.args.get("vendor_type_name")
    vendor_subcategory_id = request.args.get("vendor_subcategory_id")
    sort_by = request.args.get("sort_by")
    group_by_type = request.args.get("group_by_type", "false").lower() == "true"

    # pass the SQLAlchemy session explicitly
    result = vendor_fetch(
        db.session,
        page=page,
        per_page=per_page,
        city=city,
        vendor_type_name=vendor_type_name,
        vendor_subcategory_id=vendor_subcategory_id,
        q=q,
        sort_by=sort_by,
        group_by_type=group_by_type,
    )
    return jsonify(result)
