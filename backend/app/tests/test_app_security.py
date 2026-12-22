import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient

from backend.app import main


@pytest.fixture
def dist_dir(tmp_path, monkeypatch):
    dist = tmp_path / "dist"
    dist.mkdir()
    (dist / "index.html").write_text("app shell", encoding="utf-8")
    (dist / "logo.svg").write_text("logo", encoding="utf-8")
    (tmp_path / "secret.env").write_text("private", encoding="utf-8")
    monkeypatch.setattr(main, "DIST_DIR", dist)
    return dist


def test_spa_serves_build_files(dist_dir):
    assert main.serve_spa("logo.svg").path == str((dist_dir / "logo.svg").resolve())


@pytest.mark.parametrize("path", ["../secret.env", "assets/../../secret.env"])
def test_spa_never_serves_files_outside_the_build(dist_dir, path):
    assert main.serve_spa(path).path == str(dist_dir / "index.html")


def test_spa_encoded_traversal_over_http(dist_dir):
    response = TestClient(main.app).get("/%2e%2e/secret.env")
    assert "private" not in response.text


def test_spa_unknown_api_path_is_404(dist_dir):
    with pytest.raises(HTTPException) as error:
        main.serve_spa("api/unknown")
    assert error.value.status_code == 404


def test_cors_allows_only_configured_origins():
    client = TestClient(main.app)
    allowed = client.get("/health", headers={"Origin": "http://localhost:5173"})
    blocked = client.get("/health", headers={"Origin": "https://example.com"})
    assert allowed.headers["access-control-allow-origin"] == "http://localhost:5173"
    assert "access-control-allow-origin" not in blocked.headers
