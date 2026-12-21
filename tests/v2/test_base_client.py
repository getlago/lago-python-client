import json
from typing import Optional

import httpx
import pytest

from lago_python_client import Client as V1Client
from lago_python_client.exceptions import LagoApiError, LagoRateLimitError
from lago_python_client.v2 import ApiError, Client, RateLimitError, ResponseDecodeError
from lago_python_client.v2.base_client import BaseClient, serialize
from lago_python_client.v2.base_model import Field, StrictBool, StrictStr, V2Model, V2ResponseModel


class ItemInput(V2Model):
    name: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    enabled: Optional[StrictBool] = None


class ItemObject(V2ResponseModel):
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = None


class ItemEnvelope(V2ResponseModel):
    item: ItemObject = Field(...)


@pytest.fixture
def resource():
    return BaseClient(Client(api_key="test-key", retry_on_rate_limit=False))


def test_configuration_preserves_the_v1_endpoint():
    assert V1Client().base_api_url == "https://api.getlago.com/api/v1/"
    assert Client().base_api_url == "https://api.getlago.com/api/v2/"
    assert Client(api_url="https://api.eu.getlago.com/").base_api_url == "https://api.eu.getlago.com/api/v2/"
    assert Client(api_url="http://localhost:3000/lago/").base_api_url == "http://localhost:3000/lago/api/v2/"


@pytest.mark.parametrize("suffix", ["", "/"])
def test_customer_listing_preserves_configured_base_path(suffix, httpx_mock):
    client = Client(api_url=f"http://localhost:3000/billing{suffix}")
    httpx_mock.add_response(
        url="http://localhost:3000/billing/api/v2/customers?limit=20",
        json={"customers": [], "meta": {"next_cursor": None, "prev_cursor": None}},
    )
    assert client.customers.find_all({"limit": 20})["customers"] == []


def test_input_serialization_preserves_explicit_values_without_mutating_the_input():
    item = ItemInput(name="Example", description=None, enabled=False, extra={"values": []})
    expected = {"name": "Example", "description": None, "enabled": False, "extra": {"values": []}}
    assert serialize(item) == expected
    assert serialize(ItemInput(name="Example")) == {"name": "Example"}
    assert item.description is None
    assert item.enabled is False


def test_request_body_root_response_model_and_headers(resource, httpx_mock):
    httpx_mock.add_response(json={"item": {"code": "item-1", "description": None, "precise_amount": "1.234567890123"}})
    result = resource._request(
        "PATCH",
        "/items/{code}",
        ItemEnvelope,
        code="item-1",
        input_object=ItemInput(description=None, enabled=False),
        body_root="item",
        result_key="item",
    )
    request = httpx_mock.get_request()
    assert json.loads(request.content) == {"item": {"description": None, "enabled": False}}
    assert request.headers["Authorization"] == "Bearer test-key"
    assert request.headers["Content-Type"] == "application/json"
    assert isinstance(result, ItemObject)
    assert result.precise_amount == "1.234567890123"
    assert result.description is None
    with pytest.raises(TypeError):
        result.code = "changed"


def test_parent_child_identifiers_and_query_options(resource, httpx_mock):
    httpx_mock.add_response(json={"items": [], "meta": {"next_cursor": None}})
    resource.path_params["parent"] = "parent/one"
    result = resource._request(
        "GET",
        "/parents/{parent}/items/{code}",
        None,
        code="reference.name +/#%",
        options={
            "currencies": ["EUR", "USD"],
            "metadata": {"team": "a&b"},
            "after": "+/=",
            "flag": False,
            "skip": None,
        },
    )
    request = httpx_mock.get_request()
    assert request.url.raw_path.startswith(b"/api/v2/parents/parent%2Fone/items/reference%2Ename%20%2B%2F%23%25?")
    assert request.url.params.get_list("currencies[]") == ["EUR", "USD"]
    assert request.url.params["metadata[team]"] == "a&b"
    assert request.url.params["after"] == "+/="
    assert request.url.params["flag"] == "false"
    assert "skip" not in request.url.params
    assert result == {"items": [], "meta": {"next_cursor": None}}


@pytest.mark.parametrize("identifier", [None, ""])
def test_empty_identifiers_fail_before_request(resource, identifier):
    with pytest.raises(ValueError, match="identifiers"):
        resource._request("GET", "/items/{code}", None, code=identifier)


@pytest.mark.parametrize("status", [400, 401, 403, 404, 422, 500])
def test_structured_http_errors(resource, status, httpx_mock):
    body = {"code": "validation_errors", "details": [{"code": "value_is_mandatory", "field": "name", "meta": {}}]}
    httpx_mock.add_response(status_code=status, json=body)
    with pytest.raises(ApiError) as caught:
        resource._request("GET", "/items", None)
    assert isinstance(caught.value, LagoApiError)
    assert caught.value.status_code == status
    assert caught.value.code == "validation_errors"
    assert caught.value.details == body["details"]
    assert caught.value.response == body


def test_non_json_error_body_is_preserved(resource, httpx_mock):
    httpx_mock.add_response(status_code=502, text="Bad gateway")
    with pytest.raises(ApiError) as caught:
        resource._request("GET", "/items", None)
    assert caught.value.status_code == 502
    assert caught.value.response == "Bad gateway"
    assert caught.value.code is None
    assert caught.value.details == []


@pytest.mark.parametrize(
    "response_model,body",
    [
        (ItemEnvelope, '{"item": {"name": "Created"}}'),
        (ItemEnvelope, "<html>Unexpected response</html>"),
        (None, "<html>Unexpected response</html>"),
    ],
)
def test_successful_response_decode_errors_preserve_http_context_without_retrying(response_model, body, httpx_mock):
    httpx_mock.add_response(status_code=200, text=body, headers={"x-request-id": "request-123"})
    resource = BaseClient(Client(max_retries=3, retry_on_rate_limit=True))

    with pytest.raises(ResponseDecodeError) as caught:
        resource._request("POST", "/items", response_model, input_object={"item": {"name": "Created"}})

    error = caught.value
    assert isinstance(error, (ApiError, LagoApiError))
    assert error.status_code == 200
    assert error.url == "https://api.getlago.com/api/v2/items"
    assert error.response == body
    assert error.headers["x-request-id"] == "request-123"
    assert error.detail == "Could not decode API v2 response"
    assert isinstance(error.__cause__, ValueError)
    assert len(httpx_mock.get_requests()) == 1


@pytest.mark.parametrize("max_retries,enabled,count", [(3, False, 1), (0, True, 1), (1, True, 2)])
def test_exhausted_rate_limit_errors(max_retries, enabled, count, httpx_mock):
    body = {"code": "rate_limit_exceeded", "details": []}
    for _ in range(count):
        httpx_mock.add_response(
            status_code=429, json=body, headers={"x-ratelimit-reset": "0", "x-ratelimit-limit": "100"}
        )
    resource = BaseClient(Client(max_retries=max_retries, retry_on_rate_limit=enabled))
    with pytest.raises(RateLimitError) as caught:
        resource._request("GET", "/items", None)
    assert isinstance(caught.value, (ApiError, LagoRateLimitError))
    assert caught.value.code == "rate_limit_exceeded"
    assert caught.value.limit == 100
    assert len(httpx_mock.get_requests()) == count


def test_retries_preserve_body_timeout_and_rate_limit_callback(httpx_mock, monkeypatch):
    delays, observations = [], []
    monkeypatch.setattr("lago_python_client.v2.base_client.wait_for_retry", delays.append)
    httpx_mock.add_response(status_code=429, json={"code": "rate_limit_exceeded"}, headers={"x-ratelimit-reset": "2"})
    httpx_mock.add_response(json={"item": {"code": "item-1"}}, headers={"x-ratelimit-remaining": "90"})
    resource = BaseClient(Client(max_retries=1, on_rate_limit_info=observations.append))
    resource._request(
        "PATCH", "/items/item-1", ItemEnvelope, input_object={"item": {"description": None}}, timeout=httpx.Timeout(7.0)
    )
    requests = httpx_mock.get_requests()
    assert requests[0].content == requests[1].content == b'{"item": {"description": null}}'
    assert requests[1].extensions["timeout"]["read"] == pytest.approx(7.0)
    assert delays == [2.0]
    assert observations[0].remaining == 90


@pytest.mark.parametrize("body", [b"", b" \n"])
def test_empty_responses_return_none(resource, body, httpx_mock):
    httpx_mock.add_response(content=body)
    assert resource._request("POST", "/items/action", None) is None
    assert httpx_mock.get_request().content == b""
