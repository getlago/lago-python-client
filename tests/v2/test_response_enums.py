from copy import deepcopy

import pytest

from lago_python_client.v2 import Client, models
from lago_python_client.v2.base_client import serialize

from .test_contracts import SAMPLES


@pytest.mark.parametrize(
    "name,field,value",
    [
        ("ContractObject", "status", "future_status"),
        ("InvoiceObject", "invoice_type", "future_invoice_type"),
        ("FeeObject", "fee_type", "future_fee_type"),
        ("RateCardRateObject", "rate_model", "future_rate_model"),
        ("IntegrationCustomerObject", "type", "future_integration"),
        ("BillableMetricEndpointObject", "weighted_interval", "future_interval"),
        ("WebhookEndpointObject", "signature_algo", "future_algorithm"),
        ("WebhookEndpointObject", "event_types", ["future.event"]),
        ("IntegrationCustomerObject", "type", None),
        ("WebhookEndpointObject", "event_types", None),
    ],
)
def test_response_models_preserve_unknown_enum_strings_and_nullable_values(name, field, value):
    body = deepcopy(SAMPLES[name])
    body[field] = value
    result = getattr(models, name).parse_obj(body)
    assert getattr(result, field) == value
    assert serialize(result) == body


@pytest.mark.parametrize("value", [123, False, {}, []])
def test_response_enum_fields_still_reject_non_strings(value):
    body = deepcopy(SAMPLES["WebhookEndpointObject"])
    body["signature_algo"] = value
    with pytest.raises(ValueError, match="signature_algo"):
        models.WebhookEndpointObject.parse_obj(body)


def test_response_event_lists_still_reject_non_string_items():
    body = deepcopy(SAMPLES["WebhookEndpointObject"])
    body["event_types"] = [123]
    with pytest.raises(ValueError, match="event_types"):
        models.WebhookEndpointObject.parse_obj(body)


def test_request_enums_remain_strict_including_shared_webhook_events():
    with pytest.raises(ValueError, match="status"):
        models.ContractCreate(
            external_id="contract-1", external_customer_id="customer-1", code="annual", status="future"
        )
    with pytest.raises(ValueError, match="signature_algo"):
        models.WebhookEndpointCreate(webhook_url="https://billing.example/webhooks", signature_algo="future")
    with pytest.raises(ValueError, match="event_types"):
        models.WebhookEndpointCreate(webhook_url="https://billing.example/webhooks", event_types=["future.event"])
    assert models.WebhookEndpointCreate(
        webhook_url="https://billing.example/webhooks", event_types=["*"]
    ).event_types == ["*"]


def test_webhook_list_accepts_future_enum_values_without_losing_the_page(httpx_mock):
    body = deepcopy(SAMPLES["WebhookEndpointsPaginated"])
    endpoint = deepcopy(SAMPLES["WebhookEndpointObject"])
    endpoint.update(signature_algo="future_algorithm", event_types=["future.event"])
    body["webhook_endpoints"] = [endpoint]
    httpx_mock.add_response(json=body)
    result = Client().webhook_endpoints.find_all()
    assert result["webhook_endpoints"][0].signature_algo == "future_algorithm"
    assert result["webhook_endpoints"][0].event_types == ["future.event"]
    assert serialize(result) == body
