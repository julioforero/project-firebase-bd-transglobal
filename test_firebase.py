# test_firebase.py
from firebase_admin import credentials, firestore, initialize_app

cred = credentials.Certificate("serviceAccountKey.json")
app = initialize_app(cred)
db = firestore.client()
print("Conexión exitosa a Firebase Firestore")
