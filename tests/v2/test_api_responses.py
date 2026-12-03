import json
from pathlib import Path

from lago_python_client.v2 import Client
from lago_python_client.v2.base_client import serialize

RESPONSES = Path(__file__).resolve().parents[1] / "fixtures" / "v2" / "responses"


def load_response(name):
    return json.loads((RESPONSES / (name + ".json")).read_text())


def test_create_contract_accepts_api_response_without_billing_time(httpx_mock):
    response_body = load_response("contract")
    httpx_mock.add_response(method="POST", url="https://api.getlago.com/api/v2/contracts", json=response_body)
    contract = Client().contracts.create(
        {"external_id": "contract-123", "code": "annual", "external_customer_id": "customer-123"}
    )
    assert contract.code == "annual"
    assert serialize(contract) == response_body["contract"]


def test_current_usage_preserves_each_segment_from_the_api(httpx_mock):
    response_body = load_response("current_usage")
    httpx_mock.add_response(
        method="GET", url="https://api.getlago.com/api/v2/contracts/contract-123/current_usage", json=response_body
    )
    usage = Client().contracts.current_usage("contract-123")
    assert len(usage.rate_cards[0].segments) == 2
    assert usage.rate_cards[0].segments[0].rate_properties["amount"] == "1.000000000001"
    assert usage.rate_cards[0].segments[1].amount_cents == 300
    assert serialize(usage) == response_body["current_usage"]


def test_webhook_list_accepts_existing_algorithms_and_entitlement_events(httpx_mock):
    response_body = load_response("webhook_endpoints")
    httpx_mock.add_response(method="GET", url="https://api.getlago.com/api/v2/webhook_endpoints", json=response_body)
    result = Client().webhook_endpoints.find_all()
    assert [endpoint.signature_algo for endpoint in result["webhook_endpoints"]] == ["jwt", "hmac"]
    assert "contract_entitlement.deleted" in result["webhook_endpoints"][0].event_types
    assert serialize(result) == response_body


def test_wallet_invoice_preserves_credit_purchase_fee_and_wallet_references(httpx_mock):
    response_body = load_response("credit_purchase_invoice")
    invoice_id = response_body["invoice"]["lago_id"]
    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v2/invoices/{invoice_id}?expands%5B%5D=fees",
        json=response_body,
    )
    invoice = Client().invoices.find(invoice_id, {"expands": ["fees"]})
    assert invoice.invoice_type == "credit_purchase"
    assert invoice.fees[0].fee_type == "credit_purchase"
    assert invoice.fees[0].wallet_code == "prepaid"
    assert invoice.fees[0].lago_wallet_transaction_id is not None
    assert serialize(invoice) == response_body["invoice"]
