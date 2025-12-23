import hashlib
import hmac
import base64




def hash_password(raw_password: str) -> str:
	# simple salted hash - in production use bcrypt / argon2
	return hashlib.sha256(raw_password.encode('utf-8')).hexdigest()




def verify_password(raw_password: str, hashed: str) -> bool:
	return hash_password(raw_password) == hashed