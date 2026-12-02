import json
from copy import deepcopy

import httpx
import pytest

from lago_python_client.v2 import Client, models
from lago_python_client.v2.base_client import serialize

from .test_contracts import SAMPLES


def test_create_draft_contracts(httpx_mock):
    body = deepcopy(SAMPLES["Contract"])
    body["contract"]["status"] = "draft"
    httpx_mock.add_response(method="POST", json=body)
    draft = models.ContractCreate(
        external_id="contract-1", external_customer_id="customer-1", status="draft", started_at="2027-01-01T00:00:00Z"
    )
    assert Client().contracts.create(draft).status == "draft"
    assert json.loads(httpx_mock.get_request().content)["contract"]["status"] == "draft"


def test_publish_contract_without_body_and_with_query_options(httpx_mock):
    body = deepcopy(SAMPLES["Contract"])
    body["contract"]["status"] = "pending"
    httpx_mock.add_response(json=body)
    contract = Client().contracts.publish(
        "contract/1", options={"contract_code": "annual + default", "expands": ["applied_rate_cards"]}
    )
    request = httpx_mock.get_request()
    assert request.method == "POST"
    assert request.url.raw_path.startswith(b"/api/v2/contracts/contract%2F1/publish?")
    assert request.url.params["contract_code"] == "annual + default"
    assert request.url.params.get_list("expands[]") == ["applied_rate_cards"]
    assert request.content == b""
    assert contract.status == "pending"


@pytest.mark.parametrize("action", ["create", "update", "patch"])
def test_webhook_signing_keys_and_existing_positional_timeout(action, httpx_mock):
    body = deepcopy(SAMPLES["WebhookEndpoint"])
    body["webhook_endpoint"].update(
        signature_algo="standard_webhooks", signing_keys=[SAMPLES["WebhookEndpointSigningKeyObject"]]
    )
    httpx_mock.add_response(json=body)
    attributes = {"webhook_url": "https://example.com/webhooks/lago", "signature_algo": "standard_webhooks"}
    arguments = [attributes]
    if action != "create":
        arguments.append("endpoint-1")
    arguments.append(httpx.Timeout(7.0))
    endpoint = getattr(Client().webhook_endpoints, action)(*arguments, options={"expands": ["signing_keys"]})
    request = httpx_mock.get_request()
    assert json.loads(request.content) == {"webhook_endpoint": attributes}
    assert request.url.params.get_list("expands[]") == ["signing_keys"]
    assert request.extensions["timeout"]["read"] == pytest.approx(7.0)
    assert endpoint.signature_algo == "standard_webhooks"
    assert isinstance(endpoint.signing_keys[0], models.WebhookEndpointSigningKeyObject)


@pytest.mark.parametrize("model", [models.RatePropertiesInput, models.RatePropertiesObject])
@pytest.mark.parametrize("value", [[], ["region"], None])
def test_rate_properties_reject_removed_pricing_group_keys(model, value):
    with pytest.raises(ValueError, match="pricing_group_keys"):
        model(pricing_group_keys=value)


@pytest.mark.parametrize("model", [models.RatePropertiesInput, models.RatePropertiesObject])
def test_rate_properties_keep_other_model_specific_properties(model):
    properties = model(amount="1.25", custom_model={"pricing_group_keys": ["region"]})
    assert serialize(properties) == {"amount": "1.25", "custom_model": {"pricing_group_keys": ["region"]}}


@pytest.mark.parametrize("model", [models.ContractAppliedRateCardObject, models.PlanAppliedRateCardObject])
def test_applied_rate_card_product_identifiers_are_preserved(model):
    sample = deepcopy(SAMPLES[model.__name__])
    sample.update(product_code="storage", product_filter_code=None)
    card = model.parse_obj(sample)
    assert card.product_code == "storage"
    assert card.product_filter_code is None
    assert "product_filter_code" in card.__fields_set__
