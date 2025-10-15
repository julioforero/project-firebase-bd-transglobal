# crud_service.py
from typing import Dict, List
import pandas as pd
from firebase_config import get_db

class CrudService:
    def __init__(self, collection_name: str = "personas"):
        self.db = get_db()
        self.col = self.db.collection(collection_name)


    def importar_csv(self, path_csv: str) -> int:
        df = pd.read_csv(path_csv)
        count = 0
        for rec in df.to_dict(orient="records"):
            # convertir id a string si existe, o dejarlo vacío
            doc_id = str(rec.get("id")) if pd.notna(rec.get("id")) else None
            doc_ref = self.col.document(doc_id) if doc_id else self.col.document()
            # eliminar el id del diccionario para no guardarlo dos veces
            rec.pop("id", None)
            doc_ref.set(rec)
            count += 1
        return count


    def crear(self, data: Dict) -> str:
        ref = self.col.document(data.get("id")) if data.get("id") else self.col.document()
        ref.set(data)
        return ref.id

    def leer_todos(self) -> List[Dict]:
        return [{**d.to_dict(), "doc_id": d.id} for d in self.col.stream()]

    def actualizar(self, doc_id: str, nuevos: Dict) -> None:
        self.col.document(doc_id).update(nuevos)

    def eliminar(self, doc_id: str) -> None:
        self.col.document(doc_id).delete()
