from collections import Counter
from extensions import db

from models.userinteraction import UserInteraction
from models.vendor import Vendor


# very simple recommender — top popular vendors by interaction count


def recommend_for_user(user_id, top_n=10, city=None):
	qry = db.session.query(UserInteraction.vendor_id).filter(UserInteraction.action == 'view')
	if user_id:
		# prefer interactions by same user first (this is simplistic)
		user_q = db.session.query(UserInteraction.vendor_id).filter(UserInteraction.user_id == user_id)
		user_items = [r[0] for r in user_q.limit(50).all()]
	else:
		user_items = []

	# global popularity
	rows = db.session.query(UserInteraction.vendor_id).all()
	counts = Counter(r[0] for r in rows)

	# sort vendors by counts and optionally city
	vendor_ids = [vid for vid, _ in counts.most_common()]
	if city:
		vendor_ids = [v.id for v in db.session.query(Vendor).filter(Vendor.id.in_(vendor_ids), Vendor.city.ilike(f"%{city}%")).all()]

	# merge user_items first
	final = list(dict.fromkeys(user_items + vendor_ids))
	return final[:top_n]