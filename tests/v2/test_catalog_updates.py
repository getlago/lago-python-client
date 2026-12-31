import json
from copy import deepcopy

import pytest

from lago_python_client.exceptions import LagoApiError
from lago_python_client.v2 import Client, models
from lago_python_client.v2.base_client import serialize

from .test_contracts import SAMPLES


def test_current_usage_preserves_segment_prices(httpx_mock):
    response = deepcopy(SAMPLES["ContractUsage"])
    response["current_usage"]["rate_cards"] = [
        {
            "rate_card_code": "requests",
            "rate_card_name": "Requests",
            "product_code": "api_requests",
            "product_name": "API requests",
            "product_category_code": None,
            "product_category_name": None,
            "product_filter_code": None,
            "product_filter_name": None,
            "invoice_display_name": "API requests",
            "product_type": "metered",
            "billable_metric_code": "requests",
            "billing_timing": "arrears",
            "rate_phase_code": None,
            "rate_phase_name": None,
            "rate_source": "rate",
            "units": "1.25",
            "events_count": 1,
            "amount_cents": 125,
            "from_datetime": "2022-04-29T08:59:51.123456Z",
            "to_datetime": "2022-04-30T08:59:51.123456Z",
            "segments": [
                {
                    "rate_model": "standard",
                    "rate_properties": {"amount": "100.000000000001"},
                    "units": "1.25",
                    "events_count": 1,
                    "amount_cents": 125,
                    "from_datetime": "2022-04-29T08:59:51.123456Z",
                    "to_datetime": "2022-04-30T08:59:51.123456Z",
                }
            ],
        }
    ]
    httpx_mock.add_response(json=response)
    usage = Client().contracts.current_usage("contract-1")
    assert usage.rate_cards[0].segments[0].rate_properties["amount"] == "100.000000000001"
    assert serialize(usage) == response["current_usage"]


def test_wallet_selector_variants_preserve_their_fields():
    sample = deepcopy(SAMPLES["PlanWalletObject"])
    selectors = [
        {"type": "fee_type", "code": "metered"},
        {"type": "product_category", "code": "compute"},
        {"type": "product", "code": "api_requests", "with_product_filters": False},
        {"type": "product_filters", "code": "eu", "product_code": "api_requests"},
    ]
    sample["applies_to"] = {"include": selectors}
    wallet = models.PlanWalletObject.parse_obj(sample)
    assert serialize(wallet)["applies_to"]["include"] == selectors
    assert wallet.applies_to.include[2].with_product_filters is False
    assert wallet.applies_to.include[3].product_code == "api_requests"


@pytest.mark.parametrize("algorithm", ["jwt", "hmac", "standard_webhooks"])
def test_existing_webhook_algorithms_and_entitlement_events(algorithm):
    sample = deepcopy(SAMPLES["WebhookEndpointObject"])
    sample.update(signature_algo=algorithm, event_types=["plan_entitlement.created", "contract_entitlement.deleted"])
    endpoint = models.WebhookEndpointObject.parse_obj(sample)
    assert serialize(endpoint) == sample


def test_contract_entitlement_value_accepts_null(httpx_mock):
    sample = deepcopy(SAMPLES["ContractEntitlement"])
    httpx_mock.add_response(method="PATCH", json=sample)
    result = Client().contract_entitlements("contract-1").patch_value({"value": None}, "analytics", "seats")
    assert json.loads(httpx_mock.get_request().content) == {"value": None}
    assert serialize(result) == sample["contract_entitlement"]


def test_contract_responses_do_not_require_removed_billing_time():
    sample = deepcopy(SAMPLES["ContractObject"])
    assert "billing_time" not in sample
    assert "billing_time" not in models.ContractCreate.__fields__
    assert serialize(models.ContractObject.parse_obj(sample)) == sample


def test_contract_alert_create_sends_the_lifetime_window(httpx_mock):
    httpx_mock.add_response(method="POST", json=SAMPLES["ContractAlert"])
    body = {
        "code": "usage_warning",
        "alert_type": "usage_amount",
        "scope": [],
        "window": {"type": "lifetime"},
        "thresholds": [{"value": "100.0"}],
    }
    alert = Client().contract_alerts("contract-1").create(models.ContractAlertCreate(**body))
    assert json.loads(httpx_mock.get_request().content) == {"alert": body}
    assert alert.window.type == "lifetime"


def test_contract_alert_create_does_not_send_an_omitted_window(httpx_mock):
    httpx_mock.add_response(method="POST", json=SAMPLES["ContractAlert"])
    body = {"code": "usage_warning", "alert_type": "usage_amount", "scope": [], "thresholds": [{"value": "100.0"}]}
    Client().contract_alerts("contract-1").create(models.ContractAlertCreate(**body))
    assert json.loads(httpx_mock.get_request().content) == {"alert": body}


def test_contract_alert_responses_do_not_require_window():
    sample = deepcopy(SAMPLES["ContractAlertObject"])
    del sample["window"]
    alert = models.ContractAlertObject.parse_obj(sample)
    assert alert.window is None
    assert serialize(alert) == sample


@pytest.mark.parametrize(
    "name,field,value",
    [
        ("InvoiceObject", "invoice_type", "credit_purchase"),
        ("FeeObject", "fee_type", "credit_purchase"),
        ("IntegrationCustomerObject", "type", "quickbooks"),
    ],
)
def test_response_types_accept_catalog_values(name, field, value):
    sample = deepcopy(SAMPLES[name])
    sample[field] = value
    assert getattr(getattr(models, name).parse_obj(sample), field) == value


@pytest.mark.parametrize(
    "owner,identifier,key,path",
    [
        ("plan", "standard", "plan_entitlements", "/plans/standard/entitlements"),
        ("contract", "contract-1", "contract_entitlements", "/contracts/contract-1/entitlements"),
    ],
)
def test_entitlement_lists_are_cursor_paginated(owner, identifier, key, path, httpx_mock):
    meta = {"next_cursor": "next", "prev_cursor": None, "total_count": 30}
    httpx_mock.add_response(method="GET", json={key: [], "meta": meta})

    result = getattr(Client(), owner + "_entitlements")(identifier).find_all(
        {"limit": 10, "after": "cursor", "include_total_count": True}
    )

    request = httpx_mock.get_request()
    assert request.url.path.endswith(path)
    assert dict(request.url.params) == {"limit": "10", "after": "cursor", "include_total_count": "true"}
    assert result[key] == []
    assert result["meta"] == meta


@pytest.mark.parametrize(
    "owner,identifier,status,body",
    [
        (
            "plan",
            "standard",
            400,
            {
                "code": "invalid_pagination_parameter",
                "details": [{"code": "invalid_cursor", "field": "after", "meta": {}}],
            },
        ),
        (
            "contract",
            "contract-1",
            404,
            {
                "code": "resource_not_found",
                "details": [{"code": "not_found", "field": "base", "meta": {"resource": "contract"}}],
            },
        ),
    ],
)
def test_entitlement_list_errors_raise(owner, identifier, status, body, httpx_mock):
    httpx_mock.add_response(method="GET", status_code=status, json=body)

    with pytest.raises(LagoApiError) as caught:
        getattr(Client(), owner + "_entitlements")(identifier).find_all({"after": "bad"})

    assert caught.value.status_code == status
    assert caught.value.code == body["code"]
    assert caught.value.details == body["details"]
