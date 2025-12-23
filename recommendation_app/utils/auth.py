from functools import wraps
from flask import request, jsonify


# simple API key auth helper — replace with JWT or real auth in production


def require_api_key(func):
	@wraps(func)
	def wrapper(*args, **kwargs):
		key = request.headers.get('X-API-KEY')
		if key != 'dev-key':
			return jsonify({'error': 'Unauthorized'}), 401
		return func(*args, **kwargs)

	return wrapper