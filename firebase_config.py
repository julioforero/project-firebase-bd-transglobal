# firebase_config.py
import firebase_admin
from firebase_admin import credentials, firestore

_app = None
_db = None

def get_db():
    global _app, _db
    if _db is not None:
        return _db
    cred = credentials.Certificate("serviceAccountKey.json")
    _app = firebase_admin.initialize_app(cred)
    _db = firestore.client()
    return _db
