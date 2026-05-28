from app.api.routes import _build_share_url


class FakeRequest:
    base_url = "http://10.0.0.12:8000/"


def test_build_share_url_points_to_app_root():
    assert _build_share_url(FakeRequest(), "abc123") == "http://10.0.0.12:8000/?share=abc123"
