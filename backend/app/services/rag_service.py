import chromadb

from app.config import get_settings


class RagService:
    def __init__(self):
        settings = get_settings()
        self.client = chromadb.HttpClient(
            host=settings.CHROMADB_HOST, port=settings.CHROMADB_PORT_INTERNAL
        )
        self._collection_name = settings.CHROMADB_COLLECTION

    def _get_collection(self, collection_name: str | None = None):
        name = collection_name or self._collection_name
        return self.client.get_or_create_collection(
            name=name, metadata={"hnsw:space": "cosine"}
        )

    def add_documents(
        self,
        documents: list[str],
        metadatas: list[dict],
        ids: list[str],
        collection_name: str | None = None,
    ) -> dict:
        collection = self._get_collection(collection_name)
        collection.add(documents=documents, metadatas=metadatas, ids=ids)
        return {"added": len(ids)}

    def query(
        self,
        query_text: str,
        top_k: int = 5,
        collection_name: str | None = None,
        where: dict | None = None,
    ) -> list[dict]:
        collection = self._get_collection(collection_name)
        kwargs = {"query_texts": [query_text], "n_results": top_k}
        if where:
            kwargs["where"] = where
        results = collection.query(**kwargs)
        items = []
        for i in range(len(results["ids"][0])):
            items.append(
                {
                    "id": results["ids"][0][i],
                    "content": results["documents"][0][i],
                    "metadata": results["metadatas"][0][i],
                    "distance": results["distances"][0][i] if results["distances"] else 0.0,
                }
            )
        return items

    def delete_document(self, project_id: str, document_id: str, collection_name: str | None = None):
        collection = self._get_collection(collection_name)
        try:
            collection.delete(where={"document_id": document_id})
        except Exception:
            pass

    def delete_project_documents(self, project_id: str, collection_name: str | None = None):
        collection = self._get_collection(collection_name)
        try:
            collection.delete(where={"project_id": project_id})
        except Exception:
            pass

    def list_project_documents(self, project_id: str, collection_name: str | None = None) -> list[dict]:
        collection = self._get_collection(collection_name)
        try:
            results = collection.get(where={"project_id": str(project_id)})
            metadatas = results.get("metadatas", [])
            
            doc_map = {}
            for meta in metadatas:
                if not meta:
                    continue
                doc_id = meta.get("document_id") or meta.get("filename")
                if not doc_id:
                    continue
                if doc_id not in doc_map:
                    doc_map[doc_id] = {
                        "document_id": doc_id,
                        "filename": meta.get("filename", "unknown"),
                        "doc_type": meta.get("doc_type", "unknown"),
                        "total_chunks": meta.get("total_chunks", 1),
                    }
            return list(doc_map.values())
        except Exception:
            return []
