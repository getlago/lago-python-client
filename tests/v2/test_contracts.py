import json
from pathlib import Path

import httpx
import pytest

from lago_python_client.v2 import Client, models
from lago_python_client.v2.base_client import query_pairs, serialize
from lago_python_client.v2.client import OPENAPI_REVISION

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures" / "v2"
CONTRACTS = json.loads((FIXTURES / "contracts.json").read_text())
SAMPLES = json.loads((FIXTURES / "schema_samples.json").read_text())


def test_pinned_operation_coverage():
    assert CONTRACTS["openapi_revision"] == OPENAPI_REVISION
    assert len(CONTRACTS["operations"]) == 156
    assert len(SAMPLES) == 188


@pytest.mark.parametrize("name", SAMPLES, ids=list(SAMPLES))
def test_models_parse_openapi_examples_without_losing_fields(name):
    model = getattr(models, name)
    if not hasattr(model, "parse_obj"):
        return
    sample = SAMPLES[name]
    parsed = model.parse_obj(sample)
    assert parsed.dict(by_alias=True, exclude_unset=True) == sample


@pytest.mark.parametrize("operation", CONTRACTS["operations"], ids=lambda item: item["operation_id"])
def test_operation_http_contract(operation, httpx_mock):
    client = Client(api_key="test-key", retry_on_rate_limit=False)
    identifiers = {name: name + "-123" for name in operation["parents"] + operation["ids"]}
    resource = getattr(client, operation["resource"])
    if operation["parents"]:
        resource = resource(*(identifiers[name] for name in operation["parents"]))
    path = operation["path"].format(**identifiers)
    response_schema = operation["response_schema"]
    response = SAMPLES[response_schema] if response_schema else None
    query = operation.get("query", {})
    url = httpx.URL("https://api.getlago.com/api/v2" + path, params=query_pairs(query))
    httpx_mock.add_response(method=operation["http"], url=url, json=response)
    arguments = [identifiers[name] for name in operation["ids"]]
    input_name = operation["request_schema"]
    expected_body = dict(SAMPLES[input_name]) if input_name else None
    if input_name:
        root = operation["request_root"]
        attributes = expected_body.setdefault(root, {}) if root else expected_body
        if operation["body_first"]:
            arguments.insert(0, attributes)
        else:
            arguments.append(attributes)
    result = getattr(resource, operation["action"])(*arguments, **({"options": query} if query else {}))

    request = httpx_mock.get_request()
    assert request.headers["Authorization"] == "Bearer test-key"
    assert request.headers["Content-Type"] == "application/json"
    assert (json.loads(request.content) if request.content else None) == expected_body
    expected = response[operation["response_root"]] if operation["response_root"] else response
    assert serialize(result) == expected
