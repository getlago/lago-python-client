"""Test error details for standard and non-standard HTTP responses."""

import pytest
from httpx import Request, Response

from lago_python_client.exceptions import LagoApiError
from lago_python_client.services.response import verify_response


@pytest.mark.parametrize("status_code, detail", [(502, "Bad Gateway"), (520, "Unknown Error"), (524, "Unknown Error")])
def test_verify_response_preserves_http_error(status_code, detail):
    url = "https://example.test/resource"
    body = {"status": status_code, "error": "upstream"}
    response = Response(status_code, json=body, request=Request("GET", url))

    with pytest.raises(LagoApiError) as exc:
        verify_response(response)

    assert exc.value.status_code == status_code
    assert exc.value.detail == detail
    assert exc.value.url == url
    assert exc.value.response == body
    assert exc.value.headers == response.headers


def test_unknown_http_status_preserves_explicit_detail():
    error = LagoApiError(status_code=520, url=None, response=None, detail="Upstream error")

    assert error.detail == "Upstream error"
