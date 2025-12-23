# models/vendor_subcategories.py
from extensions import db

class VendorSubcategories(db.Model):
    __tablename__ = "vendor_subcategories"

    id = db.Column(db.Integer, primary_key=True)
    vendor_type_id = db.Column(db.Integer)
    name = db.Column(db.String)
    description = db.Column(db.Text)
    created_at = db.Column('created_at', db.DateTime(timezone=True))
    updated_at = db.Column('updated_at', db.DateTime(timezone=True))

    # reverse relation to VendorSubcategoryData
    subcat_data = db.relationship(
        "VendorSubcategoryData",
        back_populates="subcategory",
        lazy="select"
    )

    def __repr__(self):
        return f"<VendorSubcategories id={self.id} name={self.name!r}>"
