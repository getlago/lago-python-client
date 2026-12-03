import os

import pytest
from pytest_httpx import HTTPXMock

from lago_python_client.client import Client
from lago_python_client.exceptions import LagoApiError, LagoRateLimitError
from lago_python_client.models import (
    Customer,
    Invoice,
    InvoiceCustomSectionInput,
    InvoiceFee,
    InvoiceFeesList,
    InvoiceMetadata,
    InvoiceMetadataList,
    InvoicePreview,
    OneOffInvoice,
    PaymentMethod,
)


def update_invoice_object():
    metadata = InvoiceMetadata(key="key", value="value")
    metadata_list = InvoiceMetadataList(__root__=[metadata])

    return Invoice(payment_status="failed", metadata=metadata_list)


def one_off_invoice_object():
    fee = InvoiceFee(add_on_code="123", description="desc")
    fees_list = InvoiceFeesList(__root__=[fee])

    return OneOffInvoice(customer_external_id="external", currency="EUR", fees=fees_list)


def invoice_preview():
    customer = Customer(name="John Doe", external_id="test1")

    return InvoicePreview(customer=customer, plan_code="test", billing_time="anniversary", subscription_at="2025-01-24")


def mock_response(mock="invoice"):
    this_dir = os.path.dirname(os.path.abspath(__file__))
    my_data_path = os.path.join(this_dir, "fixtures/" + mock + ".json")

    with open(my_data_path, "rb") as invoice_response:
        return invoice_response.read()


def mock_payment_url_response():
    this_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(this_dir, "fixtures/payment_url.json")

    with open(data_path, "rb") as payment_url_response:
        return payment_url_response.read()


def test_valid_update_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="PUT",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba",
        content=mock_response(),
    )
    response = client.invoices.update(update_invoice_object(), "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    assert response.status == "finalized"
    assert response.payment_status == "failed"
    assert response.metadata.__root__[0].key == "key"
    assert response.metadata.__root__[0].value == "value"


def test_valid_create_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices",
        content=mock_response(mock="one_off_invoice"),
    )
    response = client.invoices.create(one_off_invoice_object())

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    assert response.invoice_type == "one_off"
    assert response.fees.__root__[0].precise_unit_amount == "9.52"
    assert response.fees.__root__[0].item.invoice_display_name == "one_off_invoice_display_name"
    assert response.fees.__root__[0].amount_details == {}


def test_valid_create_invoice_request_with_payment_method(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    payment_method = PaymentMethod(payment_method_type="card", payment_method_id="pm_123")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices",
        content=mock_response(mock="one_off_invoice"),
    )
    invoice = one_off_invoice_object()
    invoice.payment_method = payment_method
    response = client.invoices.create(invoice)

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    assert response.invoice_type == "one_off"


def test_invalid_create_invoice_request_with_payment_method(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    payment_method = PaymentMethod(payment_method_type="provider", payment_method_id="invalid-id")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices",
        status_code=422,
        json={
            "status": 422,
            "error": "Unprocessable Entity",
            "code": "validation_errors",
            "error_details": {"payment_method": ["invalid_payment_method"]},
        },
    )

    invoice = one_off_invoice_object()
    invoice.payment_method = payment_method

    with pytest.raises(LagoApiError):
        client.invoices.create(invoice)


def test_invalid_create_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices",
        status_code=401,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.invoices.create(one_off_invoice_object())


def test_invalid_update_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")

    httpx_mock.add_response(
        method="PUT",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba",
        status_code=401,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.invoices.update(update_invoice_object(), "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")


def test_valid_find_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    identifier = "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/invoices/" + identifier,
        content=mock_response(),
    )
    response = client.invoices.find(identifier)

    assert response.lago_id == identifier
    assert response.purchase_order_number == "PO-123"
    assert response.total_paid_amount_cents == 60
    assert response.total_offsetted_credit_note_amount_cents == 10
    assert response.progressive_billing_trigger is None
    assert response.self_billed is False
    assert response.xml_url == "https://getlago.com/invoice/xml"
    assert response.voided_at is None


def test_valid_find_invoice_request_with_progressive_billing_trigger(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    identifier = "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    content = mock_response().replace(
        b'"progressive_billing_trigger": null',
        b'"progressive_billing_trigger": "wallet_expiration"',
    )

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/invoices/" + identifier,
        content=content,
    )
    response = client.invoices.find(identifier)

    assert response.progressive_billing_trigger == "wallet_expiration"


def test_invalid_find_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    identifier = "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/invoices/" + identifier,
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.invoices.find(identifier)


def test_valid_find_all_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/invoices",
        content=mock_response(mock="invoice_index"),
    )
    response = client.invoices.find_all()

    assert response["invoices"][0].lago_id == "b7ab2926-1de8-4428-9bcd-779314ac1111"
    assert response["meta"]["current_page"] == 1


def test_valid_find_all_invoice_request_with_options(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/invoices?per_page=2&page=1",
        content=mock_response(mock="invoice_index"),
    )
    response = client.invoices.find_all({"per_page": 2, "page": 1})

    assert response["invoices"][1].lago_id == "b7ab2926-1de8-4428-9bcd-779314ac1222"
    assert response["meta"]["current_page"] == 1


def test_invalid_find_all_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/invoices",
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.invoices.find_all()


def test_valid_download_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/download",
        content=mock_response(),
    )
    response = client.invoices.download("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"


def test_valid_refresh_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="PUT",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/refresh",
        content=mock_response(),
    )
    response = client.invoices.refresh("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"


def test_valid_retry_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/retry",
        content=mock_response(),
    )
    response = client.invoices.retry("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"


def test_valid_lose_dispute_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="PUT",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/lose_dispute",
        content=mock_response(),
    )
    response = client.invoices.lose_dispute("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"


def test_valid_finalize_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="PUT",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/finalize",
        content=mock_response(),
    )
    response = client.invoices.finalize("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"


def test_valid_void_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/void",
        content=mock_response(),
    )
    response = client.invoices.void("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"


def test_valid_destroy_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="DELETE",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba",
        content=mock_response(),
    )
    response = client.invoices.destroy("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"


def test_invalid_destroy_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="DELETE",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba",
        status_code=422,
        content=b"",
    )
    with pytest.raises(LagoApiError):
        client.invoices.destroy("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")


def test_valid_retry_payment_invoice_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/retry_payment",
        content=mock_response(),
    )
    response = client.invoices.retry_payment("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"


def test_valid_retry_payment_invoice_request_with_payment_method(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    payment_method = PaymentMethod(payment_method_type="card", payment_method_id="pm_123")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/retry_payment",
        status_code=200,
        content=b"",
    )
    response = client.invoices.retry_payment("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba", payment_method=payment_method)

    assert response is None


def test_valid_payment_url_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/payment_url",
        content=mock_payment_url_response(),
    )
    response = client.invoices.payment_url("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response == "https://checkout.stripe.com/c/pay/cs_test_a1cuqFkXvH"


def test_valid_preview_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices/preview",
        content=mock_response(),
    )
    response = client.invoices.preview(invoice_preview())

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    assert response.status == "finalized"
    assert response.payment_status == "failed"


def test_valid_void_invoice_request_no_options(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/void",
        content=mock_response(mock="voided_invoice"),
    )
    response = client.invoices.void_invoice("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba")

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    assert response.status == "voided"


def test_valid_void_invoice_request_with_options(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices/5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba/void",
        content=mock_response(mock="voided_invoice"),
    )
    options = {
        "generate_credit_note": True,
        "refund_amount": 1000,
        "credit_amount": 10,
    }
    response = client.invoices.void_invoice("5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba", options)

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    assert response.status == "voided"


def test_valid_create_one_off_invoice_with_invoice_custom_section(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    invoice_custom_section = InvoiceCustomSectionInput(
        skip_invoice_custom_sections=False,
        invoice_custom_section_codes=["section_code_1"],
    )

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/invoices",
        content=mock_response(mock="one_off_invoice"),
    )
    invoice = one_off_invoice_object()
    invoice.invoice_custom_section = invoice_custom_section
    response = client.invoices.create(invoice)

    assert response.lago_id == "5eb02857-a71e-4ea2-bcf9-57d3a41bc6ba"
    assert response.invoice_type == "one_off"


@pytest.mark.parametrize(
    "action",
    [
        "download",
        "retry_payment",
        "refresh",
        "retry",
        "finalize",
        "void",
        "lose_dispute",
        "payment_url",
        "preview",
        "void_invoice",
    ],
)
@pytest.mark.parametrize("policy", [{"retry_on_rate_limit": False}, {"max_retries": 0}, {"max_retries": 1}])
def test_invoice_action_rate_limit_policy(action, policy, httpx_mock: HTTPXMock, monkeypatch):
    monkeypatch.setattr("lago_python_client.services.rate_limit.time.sleep", lambda _: None)
    client = Client(api_key="test-key", **policy)
    httpx_mock.add_response(status_code=429, headers={"x-ratelimit-reset": "0"}, is_reusable=True)

    with pytest.raises(LagoRateLimitError):
        getattr(client.invoices, action)(invoice_preview() if action == "preview" else "invoice-id")

    expected_requests = 2 if policy.get("max_retries") == 1 else 1
    assert len(httpx_mock.get_requests()) == expected_requests


@pytest.mark.parametrize(
    "action",
    [
        "download",
        "retry_payment",
        "refresh",
        "retry",
        "finalize",
        "void",
        "lose_dispute",
        "payment_url",
        "preview",
        "void_invoice",
    ],
)
def test_invoice_action_rate_limit_callback(action, httpx_mock: HTTPXMock):
    captured = []
    client = Client(api_key="test-key", on_rate_limit_info=captured.append)
    httpx_mock.add_response(
        content=mock_payment_url_response() if action == "payment_url" else mock_response(),
        headers={"x-ratelimit-limit": "100", "x-ratelimit-remaining": "42"},
    )

    getattr(client.invoices, action)(invoice_preview() if action == "preview" else "invoice-id")

    assert len(captured) == 1
    assert captured[0].remaining == 42
