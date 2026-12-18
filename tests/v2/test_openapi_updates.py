import json
from copy import deepcopy

import httpx
import pytest

from lago_python_client.v2 import Client, models
from lago_python_client.v2.base_client import serialize

from .test_contracts import CONTRACTS, SAMPLES


def test_create_draft_contracts(httpx_mock):
    body = deepcopy(SAMPLES["Contract"])
    body["contract"]["status"] = "draft"
    httpx_mock.add_response(method="POST", json=body)
    draft = models.ContractCreate(
        external_id="contract-1",
        code="initial",
        external_customer_id="customer-1",
        status="draft",
        started_at="2027-01-01T00:00:00Z",
    )
    assert Client().contracts.create(draft).status == "draft"
    assert json.loads(httpx_mock.get_request().content)["contract"]["status"] == "draft"
    assert json.loads(httpx_mock.get_request().content)["contract"]["code"] == "initial"


@pytest.mark.parametrize("code", [None, "", 123])
def test_contract_creation_requires_a_nonempty_string_code(code):
    attributes = {"external_id": "contract-1", "external_customer_id": "customer-1", "code": code}
    with pytest.raises(ValueError, match="code"):
        models.ContractCreate(**attributes)


def test_contract_creation_requires_code_and_updates_do_not():
    attributes = {"external_id": "contract-1", "external_customer_id": "customer-1"}
    with pytest.raises(ValueError, match="code"):
        models.ContractCreate(**attributes)
    with pytest.raises(ValueError, match="code"):
        models.ContractCreateInput(contract=attributes)
    assert serialize(models.ContractUpdate(name="Updated contract")) == {"name": "Updated contract"}
    assert "code" not in models.ContractUpdate.__fields__


@pytest.mark.parametrize("code", [None, "initial"])
def test_contract_response_preserves_nullable_code(code, httpx_mock):
    body = deepcopy(SAMPLES["Contract"])
    body["contract"]["code"] = code
    httpx_mock.add_response(json=body)
    assert Client().contracts.find("contract-1").code == code


def test_contract_response_requires_the_code_key():
    body = deepcopy(SAMPLES["ContractObject"])
    del body["code"]
    with pytest.raises(ValueError, match="code"):
        models.ContractObject.parse_obj(body)


@pytest.mark.parametrize(
    "operation",
    [
        operation
        for operation in CONTRACTS["operations"]
        if "contract_code" in operation["query"] and operation["http"] != "GET" and operation["action"] != "publish"
    ],
    ids=lambda operation: operation["operation_id"],
)
@pytest.mark.parametrize("options", [None, {"contract_code": "annual + default"}])
def test_contract_writes_keep_positional_timeout_and_optional_selector(operation, options, httpx_mock):
    client = Client()
    identifiers = {name: name + "-123" for name in operation["parents"] + operation["ids"]}
    resource = getattr(client, operation["resource"])
    if operation["parents"]:
        resource = resource(*(identifiers[name] for name in operation["parents"]))
    httpx_mock.add_response(json=SAMPLES[operation["response_schema"]])
    arguments = [identifiers[name] for name in operation["ids"]]
    if operation["request_schema"]:
        sample = SAMPLES[operation["request_schema"]]
        arguments.insert(0, sample[operation["request_root"]] if operation["request_root"] else sample)
    arguments.append(httpx.Timeout(7.0))

    getattr(resource, operation["action"])(*arguments, **({"options": options} if options is not None else {}))

    request = httpx_mock.get_request()
    assert dict(request.url.params) == (options or {})
    assert request.extensions["timeout"]["read"] == pytest.approx(7.0)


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


@pytest.mark.parametrize(
    "model",
    [
        models.CustomerCreateIntegrationCustomersItem,
        models.CustomerUpdateIntegrationCustomersItem,
        models.CustomerBaseInputIntegrationCustomersItem,
    ],
)
def test_integration_customers_accept_quickbooks(model):
    link = model(integration_type="quickbooks", integration_code="qb_main", external_customer_id="58")
    assert serialize(link)["integration_type"] == "quickbooks"
    with pytest.raises(ValueError, match="integration_type"):
        model(integration_type="unknown_provider")


def test_customer_create_sends_a_quickbooks_link():
    customer = models.CustomerCreate(
        external_id="customer-1",
        integration_customers=[
            {"integration_type": "quickbooks", "integration_code": "qb_main", "sync_with_provider": True}
        ],
    )
    assert serialize(customer)["integration_customers"] == [
        {"integration_type": "quickbooks", "integration_code": "qb_main", "sync_with_provider": True}
    ]
