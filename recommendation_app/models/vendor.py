# models/vendor.py
from extensions import db

class Vendor(db.Model):
    __tablename__ = "vendors"

    id = db.Column(db.Integer, primary_key=True)
    businessName = db.Column('businessName', db.Text)
    email = db.Column(db.String)
    phone = db.Column(db.String)
    city = db.Column(db.Text)
    vendor_type_id = db.Column(db.Integer, db.ForeignKey('vendor_type.id'))

    # relationship to VendorType (assuming VendorType model exists)
    vendor_type = db.relationship("VendorType", back_populates="vendors", lazy="joined")

    # relationship to VendorSubcategoryData (name your code expects)
    subcategory_data = db.relationship(
        "VendorSubcategoryData",
        back_populates="vendor",
        lazy="select"   # joinedload will override this when used
    )

    def __repr__(self):
        return f"<Vendor id={self.id} businessName={self.businessName!r}>"
