import importlib
import app


def test_home_route(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))

    importlib.reload(app)

    app.app.config["TESTING"] = True

    with app.app.test_client() as client:
        response = client.get("/")

    assert response.status_code == 200
    assert b"Visits: 1" in response.data
