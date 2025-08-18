import hashlib
from ..config import settings

def phone_hash(raw: str) -> str:
    return hashlib.sha256((raw + settings.phone_salt).encode()).hexdigest()
