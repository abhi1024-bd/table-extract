# models/vendor_type.py
from extensions import db

class VendorType(db.Model):
    __tablename__ = "vendor_type"   # adapt if your real table name is different

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)

    # backref on Vendor will be 'vendor_type' (see Vendor below)
    vendors = db.relationship("Vendor", back_populates="vendor_type", lazy="select")
