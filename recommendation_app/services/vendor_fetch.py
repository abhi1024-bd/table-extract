# services/vendor_fetch.py
from sqlalchemy.orm import joinedload
from sqlalchemy import or_, func
from sqlalchemy.exc import SQLAlchemyError

from models.vendor_type import VendorType
from models.vendor import Vendor
from models.vendor_subcategory_data import VendorSubcategoryData

from services.vendor_utils import vendor_to_dict


def vendor_fetch(db_session, page=1, per_page=20, city=None, vendor_type_id=None, vendor_type_name=None,
                 vendor_subcategory_id=None, q=None, sort_by=None, group_by_type=False):
    """
    db_session: a SQLAlchemy session (e.g. db.session)
    returns: dict with keys data and meta
    """
    # base query with eager loads
    query = db_session.query(Vendor).options(
        joinedload(Vendor.vendor_type),
        joinedload(Vendor.subcategory_data).joinedload(VendorSubcategoryData.subcategory)
    )

    # filters
    if city:
        query = query.filter(Vendor.city.ilike(f"%{city}%"))
    if vendor_type_id:
        query = query.filter(Vendor.vendor_type_id == vendor_type_id)
    if vendor_type_name:
        vt = db_session.query(VendorType).filter(VendorType.name.ilike(vendor_type_name)).first()
        if vt:
            query = query.filter(Vendor.vendor_type_id == vt.id)
        else:
            return {"data": [], "meta": {"page": page, "per_page": per_page, "total": 0}}

    if vendor_subcategory_id:
        query = query.join(VendorSubcategoryData, VendorSubcategoryData.vendor_id == Vendor.id)\
                     .filter(VendorSubcategoryData.vendor_subcategory_id == vendor_subcategory_id)

    if q:
        qterm = f"%{q}%"
        query = query.filter(or_(
            Vendor.businessName.ilike(qterm),  # mapped attribute (adjust if your model uses a different name)
            Vendor.email.ilike(qterm),
            Vendor.phone.ilike(qterm),
        ))

    # sorting (this adds ORDER BY to the returned query)
    if sort_by == "name":
        query = query.order_by(Vendor.businessName.asc())
    elif sort_by == "city":
        query = query.order_by(Vendor.city.asc())
    else:
        query = query.order_by(Vendor.id.asc())

    # ----- SAFE COUNT (do not mutate `query` used later for fetching) -----
    try:
        # remove ORDER BY (Postgres can raise grouping errors if ORDER BY present during aggregate)
        count_q = query.order_by(None)

        # prefer distinct count (safe when joins exist)
        total = count_q.with_entities(func.count(func.distinct(Vendor.id))).scalar()
        if total is None:
            total = 0
    except SQLAlchemyError as e:
        # rollback the failed transaction so the connection/session is usable
        try:
            db_session.rollback()
        except Exception:
            pass

        # fallback: build distinct-id subquery and count from that
        try:
            subq = query.with_entities(Vendor.id).distinct().subquery()
            total = db_session.query(func.count()).select_from(subq).scalar() or 0
        except Exception:
            # final safety: rollback and re-raise so the caller can see the problem
            try:
                db_session.rollback()
            except Exception:
                pass
            raise

    # pagination & fetch items (use original query which still has ORDER BY/etc.)
    items = query.offset((page - 1) * per_page).limit(per_page).all()
    result = [vendor_to_dict(v) for v in items]

    if group_by_type:
        grouped = {}
        for it in result:
            vt_name = it["vendor_type"]["name"] if it.get("vendor_type") else "Unknown"
            grouped.setdefault(vt_name, []).append(it)
        return {"data": grouped, "meta": {"page": page, "per_page": per_page, "total": total}}

    return {"data": result, "meta": {"page": page, "per_page": per_page, "total": total}}
