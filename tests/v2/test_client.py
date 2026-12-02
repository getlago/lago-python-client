import json
from copy import deepcopy

import httpx
import pytest

from lago_python_client import Client as V1Client
from lago_python_client.base_model import BaseModel
from lago_python_client.exceptions import LagoApiError, LagoRateLimitError
from lago_python_client.v2 import ApiError, Client, RateLimitError, models
from lago_python_client.v2.base_client import serialize

from .test_contracts import SAMPLES


def test_version_and_custom_endpoint_configuration(httpx_mock):
    assert V1Client().base_api_url == "https://api.getlago.com/api/v1/"
    assert Client().base_api_url == "https://api.getlago.com/api/v2/"
    assert Client(api_url="https://api.eu.getlago.com/").base_api_url == "https://api.eu.getlago.com/api/v2/"
    client = Client(api_url="http://localhost:3000/lago/", api_key="local-key")
    httpx_mock.add_response(url="http://localhost:3000/lago/api/v2/taxes/vat", json=SAMPLES["Tax"])
    assert isinstance(client.taxes.find("vat"), models.TaxObject)
    assert httpx_mock.get_request().headers["Authorization"] == "Bearer local-key"


def test_supported_resources_and_actions():
    client = Client()
    assert isinstance(client.catalog_plans, type(client.plans))
    assert not hasattr(client, "wallets")
    assert not hasattr(client, "subscriptions")
    assert not hasattr(client.invoices, "create")
    assert not hasattr(client.plans, "destroy")
    assert not hasattr(client.plan_rate_phases("plan", "card"), "find")


def test_update_omits_unset_fields_and_preserves_explicit_null_false_and_zero(httpx_mock):
    client = Client()
    httpx_mock.add_response(json=SAMPLES["Customer"])
    update = models.CustomerUpdate(name="Acme", description=None, invoice_grace_period=0, sync=False)
    client.customers.patch(update, "customer-1")
    assert json.loads(httpx_mock.get_request().content) == {
        "customer": {
            "name": "Acme",
            "description": None,
            "invoice_grace_period": 0,
            "sync": False,
        }
    }
    assert "currency" not in update.__fields_set__


def test_nested_input_models_preserve_omitted_and_null_fields(httpx_mock):
    httpx_mock.add_response(json=SAMPLES["Customer"])
    customer = models.CustomerCreate(
        external_id="acme", shipping_address=models.ShippingAddressInput(city="Paris", address_line2=None)
    )
    Client().customers.create(customer)
    assert json.loads(httpx_mock.get_request().content) == {
        "customer": {"external_id": "acme", "shipping_address": {"city": "Paris", "address_line2": None}}
    }


def test_nested_inputs_and_empty_collections_are_not_mutated(httpx_mock):
    attributes = {"description": None, "metadata": [], "shipping_address": {}, "name": "Acme"}
    original = deepcopy(attributes)
    httpx_mock.add_response(json=SAMPLES["Customer"])
    Client().customers.update(attributes, "customer-1")
    assert json.loads(httpx_mock.get_request().content) == {"customer": original}
    assert attributes == original


def test_path_identifiers_and_dotted_metadata_keys_are_encoded(httpx_mock):
    httpx_mock.add_response(json={"metadata": {"remaining": "value"}})
    result = Client().credit_notes.destroy_metadata_key("credit/note", "reference.name +/#%")
    assert result == {"remaining": "value"}
    assert httpx_mock.get_request().url.raw_path == (
        b"/api/v2/credit_notes/credit%2Fnote/metadata/reference%2Ename%20%2B%2F%23%25"
    )


@pytest.mark.parametrize("identifier", [None, ""])
def test_empty_identifiers_are_rejected(identifier):
    with pytest.raises(ValueError, match="identifiers"):
        Client().customers.find(identifier)


def test_nested_parent_and_child_identifiers_are_encoded(httpx_mock):
    httpx_mock.add_response(json=SAMPLES["ContractRatePhase"])
    Client().contract_rate_phases("acme/us", "card.one").patch({"duration": None}, "phase 1")
    request = httpx_mock.get_request()
    assert request.url.raw_path == (b"/api/v2/contracts/acme%2Fus/applied_rate_cards/card%2Eone/rate_phases/phase%201")
    assert json.loads(request.content) == {"rate_phase": {"duration": None}}


def test_query_arrays_nested_filters_boolean_values_and_cursor_encoding(httpx_mock):
    httpx_mock.add_response(json={"customers": [], "meta": {"next_cursor": None, "prev_cursor": None}})
    page = Client().customers.find_all(
        {
            "after": "+/=",
            "limit": 2,
            "include_total_count": False,
            "countries[]": ["FR", "US"],
            "currencies": ["EUR", "USD"],
            "metadata": {"reference": "", "team": "a&b"},
            "search_term": None,
        }
    )
    query = httpx_mock.get_request().url.params
    assert query.get_list("countries[]") == ["FR", "US"]
    assert query.get_list("currencies[]") == ["EUR", "USD"]
    assert query["include_total_count"] == "false"
    assert query["after"] == "+/="
    assert query["metadata[reference]"] == ""
    assert query["metadata[team]"] == "a&b"
    assert "search_term" not in query
    assert page == {"customers": [], "meta": {"next_cursor": None, "prev_cursor": None}}


def test_pagination_keeps_optional_count_fields_absent(httpx_mock):
    httpx_mock.add_response(
        json={"taxes": [SAMPLES["TaxObject"]], "meta": {"next_cursor": "next", "prev_cursor": None}}
    )
    page = Client().taxes.find_all({"limit": 1})
    assert isinstance(page["taxes"][0], models.TaxObject)
    assert page["meta"] == {"next_cursor": "next", "prev_cursor": None}


def test_expansions_unknown_fields_and_precision_are_preserved(httpx_mock):
    response = deepcopy(SAMPLES["Invoice"])
    response["invoice"].update(
        created_at="2026-11-13T12:34:56.123456Z",
        future_decimal="123.4567890123456789",
        customer=SAMPLES["CustomerObject"],
    )
    httpx_mock.add_response(json=response)
    invoice = Client().invoices.find("invoice-1", {"expands": ["customer"]})
    assert invoice.created_at == "2026-11-13T12:34:56.123456Z"
    assert invoice.future_decimal == "123.4567890123456789"
    assert isinstance(invoice.customer, models.CustomerObject)
    assert "fees" not in invoice.__fields_set__
    assert httpx_mock.get_request().url.params.get_list("expands[]") == ["customer"]


def test_decimal_strings_and_union_input_types_are_not_coerced():
    assert models.RateTierInput(flat_amount="123.4567890123456789").flat_amount == "123.4567890123456789"
    assert (
        serialize(models.EventInput(transaction_id="tx", code="compute", timestamp="123.456789"))["timestamp"]
        == "123.456789"
    )
    assert serialize(models.EventInput(transaction_id="tx", code="compute", timestamp=123))["timestamp"] == 123


def test_required_nullable_fields_remain_required():
    with pytest.raises(ValueError):
        models.CursorPaginationMeta()
    assert serialize(models.CursorPaginationMeta(next_cursor=None, prev_cursor=None)) == {
        "next_cursor": None,
        "prev_cursor": None,
    }
    with pytest.raises(ValueError):
        models.TaxCreate(code="vat", name="VAT")


def test_response_models_are_immutable():
    tax = models.TaxObject.parse_obj(SAMPLES["TaxObject"])
    with pytest.raises(TypeError):
        tax.code = "changed"


def test_create_batch_wraps_events_once_and_parses_the_list(httpx_mock):
    event = models.EventInput(transaction_id="tx-1", code="compute", properties={"units": "1.25"})
    response = {"events": [{**SAMPLES["EventObject"], "transaction_id": "tx-1"}]}
    httpx_mock.add_response(json=response)
    events = Client().events.create_batch([event])
    assert json.loads(httpx_mock.get_request().content) == {"events": [serialize(event)]}
    assert isinstance(events[0], models.EventObject)
    assert events[0].transaction_id == "tx-1"


def test_unpaginated_collections_keep_their_wire_envelope(httpx_mock):
    httpx_mock.add_response(json={"rates": []})
    assert Client().rate_card_rates("card").find_all() == {"rates": []}


def test_empty_and_nullable_metadata_responses(httpx_mock):
    httpx_mock.add_response(json={"metadata": None})
    assert Client().credit_notes.replace_metadata("cn-1", {}) is None
    assert json.loads(httpx_mock.get_request().content) == {"metadata": {}}


@pytest.mark.parametrize("content", [b"", b" \n"])
def test_empty_success_responses(content, httpx_mock):
    httpx_mock.add_response(content=content)
    assert Client().payment_receipts.resend_email("receipt-1") is None


def test_retry_payment_keeps_the_documented_body_shape(httpx_mock):
    httpx_mock.add_response(content=b"")
    selection = models.RetryInvoicePaymentInput(payment_method={"payment_method_id": "pm-1"})
    assert Client().invoices.retry_payment("invoice-1", selection) is None
    assert json.loads(httpx_mock.get_request().content) == {"payment_method": {"payment_method_id": "pm-1"}}


@pytest.mark.parametrize("status", [400, 401, 403, 404, 422, 500, 599])
def test_structured_http_errors(status, httpx_mock):
    body = {"code": "validation_errors", "details": [{"code": "value_is_mandatory", "field": "name", "meta": {}}]}
    httpx_mock.add_response(status_code=status, json=body)
    with pytest.raises(ApiError) as caught:
        Client().taxes.find("vat")
    error = caught.value
    assert isinstance(error, LagoApiError)
    assert error.status_code == status
    assert error.code == "validation_errors"
    assert error.details == body["details"]
    assert error.response == body
    assert error.url == "https://api.getlago.com/api/v2/taxes/vat"


def test_non_json_http_errors_preserve_status_and_body(httpx_mock):
    httpx_mock.add_response(status_code=502, text="Bad gateway")
    with pytest.raises(ApiError) as caught:
        Client().taxes.find("vat")
    assert caught.value.status_code == 502
    assert caught.value.response == "Bad gateway"
    assert caught.value.code is None
    assert caught.value.details == []


@pytest.mark.parametrize("max_retries,enabled,count", [(3, False, 1), (0, True, 1), (1, True, 2)])
def test_exhausted_rate_limits_keep_the_error_body(max_retries, enabled, count, httpx_mock):
    body = {"code": "rate_limit_exceeded", "details": []}
    for _ in range(count):
        httpx_mock.add_response(
            status_code=429, json=body, headers={"x-ratelimit-reset": "0", "x-ratelimit-limit": "100"}
        )
    with pytest.raises(RateLimitError) as caught:
        Client(max_retries=max_retries, retry_on_rate_limit=enabled).taxes.find("vat")
    assert isinstance(caught.value, ApiError)
    assert isinstance(caught.value, LagoRateLimitError)
    assert caught.value.code == "rate_limit_exceeded"
    assert caught.value.response == body
    assert caught.value.limit == 100
    assert caught.value.reset == 0
    assert len(httpx_mock.get_requests()) == count


def test_retry_keeps_the_body_and_reports_headers(httpx_mock, monkeypatch):
    delays, observations = [], []
    monkeypatch.setattr("lago_python_client.v2.base_client.wait_for_retry", delays.append)
    httpx_mock.add_response(
        status_code=429, json={"code": "rate_limit_exceeded", "details": []}, headers={"x-ratelimit-reset": "2"}
    )
    httpx_mock.add_response(json=SAMPLES["Tax"], headers={"x-ratelimit-limit": "100", "x-ratelimit-remaining": "90"})
    client = Client(max_retries=1, on_rate_limit_info=observations.append)
    client.taxes.patch(models.TaxUpdate(description=None), "vat", timeout=httpx.Timeout(7.0))
    assert delays == [2.0]
    requests = httpx_mock.get_requests()
    assert requests[0].content == requests[1].content == b'{"tax": {"description": null}}'
    assert requests[1].extensions["timeout"]["read"] == pytest.approx(7.0)
    assert observations[0].url == "https://api.getlago.com/api/v2/taxes/vat"
    assert observations[0].remaining == 90


def test_external_compatible_input_model(httpx_mock):
    class Attributes(BaseModel):
        description: str = "default"
        name: str

    httpx_mock.add_response(json=SAMPLES["Tax"])
    Client().taxes.update(Attributes(name="VAT"), "vat")
    assert json.loads(httpx_mock.get_request().content) == {"tax": {"name": "VAT"}}
