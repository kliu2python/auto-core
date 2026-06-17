import asyncio

from app.api import routes
from app.api.routes import _build_share_url


class FakeRequest:
    base_url = "http://10.0.0.12:8000/"


def test_build_share_url_points_to_app_root():
    assert _build_share_url(FakeRequest(), "abc123") == "http://10.0.0.12:8000/?share=abc123"


def test_task_video_url_uses_versioned_api_route(monkeypatch, tmp_path):
    task_dir = tmp_path / "task_video"
    task_dir.mkdir()
    video = task_dir / "execution.mp4"
    video.write_bytes(b"mp4")
    monkeypatch.setattr(routes, "REPORTS_DIR", tmp_path)

    url = routes._task_video_url("task_video")

    assert url.startswith("/tasks/task_video/video?v=")


def test_get_task_video_serves_mp4_with_no_cache(monkeypatch, tmp_path):
    task_dir = tmp_path / "task_video"
    task_dir.mkdir()
    video = task_dir / "execution.mp4"
    video.write_bytes(b"mp4")
    monkeypatch.setattr(routes, "REPORTS_DIR", tmp_path)

    response = asyncio.run(routes.get_task_video("task_video"))

    assert str(response.path) == str(video)
    assert response.media_type == "video/mp4"
    assert response.headers["cache-control"] == "no-cache"
    assert "content-disposition" not in response.headers
