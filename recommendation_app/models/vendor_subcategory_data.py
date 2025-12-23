# models/vendor_subcategory_data.py
from extensions import db
from sqlalchemy.dialects.postgresql import JSONB

class VendorSubcategoryData(db.Model):
    __tablename__ = "vendor_subcategory_data"

    id = db.Column(db.Integer, primary_key=True)
    vendor_id = db.Column(db.Integer, db.ForeignKey('vendors.id'), index=True)
    vendor_subcategory_id = db.Column(db.Integer, db.ForeignKey('vendor_subcategories.id'), index=True)

    # the columns you listed
    attributes = db.Column(JSONB)   # jsonb
    media = db.Column(JSONB)        # jsonb
    created_at = db.Column('created_at', db.DateTime(timezone=True))
    updated_at = db.Column('updated_at', db.DateTime(timezone=True))
    status = db.Column(db.String)   # USER-DEFINED in DB — map to String or appropriate type
    storefront_completion = db.Column(db.Integer)
    is_embedded = db.Column(db.Boolean)
    embedding_error = db.Column(db.Text)
    view360_video = db.Column(db.String)

    # relationship back to Vendor
    vendor = db.relationship("Vendor", back_populates="subcategory_data", lazy="joined")

    # relationship to VendorSubcategories (the name your code expects: "subcategory")
    subcategory = db.relationship(
        "VendorSubcategories",
        back_populates="subcat_data",
        lazy="joined",
        foreign_keys=[vendor_subcategory_id]
    )

    def __repr__(self):
        return f"<VendorSubcategoryData id={self.id} vendor_id={self.vendor_id}>"
