import os

from pytest_httpx import HTTPXMock

from lago_python_client.client import Client


def mock_response():
    this_dir = os.path.dirname(os.path.abspath(__file__))
    my_data_path = os.path.join(this_dir, "fixtures/fee.json")

    with open(my_data_path, "rb") as fee_response:
        return fee_response.read()


def test_valid_find_fee_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    identifier = "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    charge_invoice_display_name = "charge_invoice_display_name"

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/fees/" + identifier,
        content=mock_response(),
    )
    response = client.fees.find(identifier)

    assert response.lago_id == identifier
    assert response.lago_customer_id == "1a901a90-1a90-1a90-1a90-1a901a901a90"
    assert response.external_customer_id == "external_customer_id"
    assert response.self_billed is False
    assert response.event_transaction_id == "transaction_1234567890"
    assert response.precise_coupons_amount_cents == "0.0"
    assert response.progressive_billing_credit_amount_cents == 0
    assert response.item.invoice_display_name == charge_invoice_display_name
    assert response.presentation_breakdowns.__root__[0].presentation_by["team"] == "engineering"
    assert response.presentation_breakdowns.__root__[0].units == "10.0"


def test_fee_response_with_fixed_charge_id():
    from lago_python_client.models.fee import FeeResponse

    fee_data = {
        "lago_id": "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba",
        "lago_charge_id": None,
        "lago_charge_filter_id": None,
        "lago_fixed_charge_id": "fc-123-456-789",
        "lago_invoice_id": "inv-123",
        "external_subscription_id": "sub-ext-123",
        "amount_cents": 5000,
        "amount_currency": "USD",
        "payment_status": "succeeded",
    }

    response = FeeResponse(**fee_data)
    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    assert response.lago_fixed_charge_id == "fc-123-456-789"
    assert response.lago_charge_id is None
