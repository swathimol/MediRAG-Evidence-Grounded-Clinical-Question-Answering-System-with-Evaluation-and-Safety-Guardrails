"""API tests with a stand-in embedder (no model download needed)."""
import numpy as np
from fastapi.testclient import TestClient

import api
from rag_core import RAG


class FakeEmbedder:
    def encode(self, texts, normalize_embeddings=True):
        v = np.array([[1.0, 0.0] if "dengue" in t.lower() else [0.0, 1.0]
                      for t in texts])
        return v if len(v) else v.reshape(0, 2)


api.rag = RAG(embedder_obj=FakeEmbedder())
client = TestClient(api.app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200 and r.json()["chunks"] > 0


def test_answer_has_sources():
    body = client.post("/ask", json={"question": "How is dengue spread?"}).json()
    assert body["mode"] == "extractive" and body["sources"]


def test_refuses_without_evidence(monkeypatch):
    monkeypatch.setattr(api, "MIN_SIM", 1.01)
    body = client.post("/ask", json={"question": "Capital of France?"}).json()
    assert body["mode"] == "refused"


def test_emergency_flag():
    body = client.post("/ask", json={"question": "I have chest pain"}).json()
    assert body["emergency_warning"] is True


def test_validation():
    assert client.post("/ask", json={"question": "hi"}).status_code == 422


def test_api_key(monkeypatch):
    monkeypatch.setattr(api, "SERVICE_API_KEY", "secret")
    q = {"question": "How is dengue spread?"}
    assert client.post("/ask", json=q).status_code == 401
    ok = client.post("/ask", json=q, headers={"X-API-Key": "secret"})
    assert ok.status_code == 200
