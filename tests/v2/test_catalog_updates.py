import json
from copy import deepcopy

import pytest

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


@pytest.mark.parametrize("owner,key", [("plan", "plan_entitlement"), ("contract", "contract_entitlement")])
def test_entitlement_create_wraps_one_feature(owner, key, httpx_mock):
    sample = SAMPLES["PlanEntitlement" if owner == "plan" else "ContractEntitlement"]
    httpx_mock.add_response(method="POST", json=sample)
    resource = getattr(Client(), owner + "_entitlements")("standard" if owner == "plan" else "contract-1")
    attributes = models.EntitlementCreate(
        feature_code="sso", values=[models.EntitlementCreateValue(privilege_code="seats", value=10)]
    )
    result = resource.create(attributes)
    assert serialize(result) == sample[key]
    assert json.loads(httpx_mock.get_request().content) == {
        "entitlement": {"feature_code": "sso", "values": [{"privilege_code": "seats", "value": 10}]}
    }


def test_contract_entitlement_value_sends_explicit_null(httpx_mock):
    httpx_mock.add_response(method="PUT", json=SAMPLES["ContractEntitlement"])
    resource = Client().contract_entitlements("contract-1")
    resource.update_value(models.ContractEntitlementValueInput(value=None), "analytics", "seats")
    request = httpx_mock.get_request()
    assert request.url.path == "/api/v2/contracts/contract-1/entitlements/analytics/values/seats"
    assert json.loads(request.content) == {"value": None}


def test_plan_entitlement_value_rejects_null():
    with pytest.raises(ValueError):
        models.PlanEntitlementValueInput(value=None)


def test_contract_responses_do_not_require_removed_billing_time():
    sample = deepcopy(SAMPLES["ContractObject"])
    assert "billing_time" not in sample
    assert "billing_time" not in models.ContractCreate.__fields__
    assert serialize(models.ContractObject.parse_obj(sample)) == sample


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
