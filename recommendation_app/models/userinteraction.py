from extensions import db

from sqlalchemy import Column, Integer, ForeignKey, String, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship


class UserInteraction(db.Model):
    __tablename__ = "userinteraction"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False)
    action = Column(String, nullable=False)
    value = Column(JSONB, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


    user = relationship("User")
    vendor = relationship("Vendor")

    def __repr__(self):
        return f"<UI user={self.user_id} vendor={self.vendor_id} action={self.action}>"
