# API v2 (beta)

The Python client supports the 210 operations in the [v2 OpenAPI specification at commit
`7991669`](https://github.com/getlago/lago-openapi/blob/7991669dbcb1b97b6fa841b1e8114efe97d0a9b3/openapi-v2.yaml).

## Configure the client

```python
import os

from lago_python_client.v2 import Client, models

client = Client(api_key=os.environ["LAGO_API_KEY"])
eu_client = Client(api_key=os.environ["LAGO_API_KEY"], api_url="https://api.eu.getlago.com/")
local_client = Client(api_key=os.environ["LAGO_API_KEY"], api_url="http://localhost:3000/")
```

Pass the server base URL without `/api/v2`. The existing top-level `lago_python_client.Client`
continues to use API v1. The v2 client uses its configured API server for event ingestion.

## Inputs and responses

Methods follow the existing Python client's naming and argument order: `create(input_object)`,
`find(identifier, options=None)`, `find_all(options=None)`, `update(input_object, identifier)`,
`patch(input_object, identifier)`, and `destroy(identifier)`.

```python
tax = client.taxes.create(models.TaxCreate(code="vat", name="VAT", rate=20))
tax = client.taxes.find("vat")
tax = client.taxes.update(models.TaxUpdate(name="VAT 20%"), "vat")
tax = client.taxes.patch(models.TaxUpdate(description=None), "vat")
```

Pass resource attributes directly. The client adds the request's JSON root key.
Methods accept the corresponding attribute model or a dictionary. Models with names such as
`TaxCreate` and `TaxUpdate` contain resource attributes; `TaxCreateInput` and `TaxUpdateInput`
represent the full OpenAPI request envelopes and are available separately.
Actions such as `retry_payment` accept their full action input model.

Unset model fields are omitted from requests. Explicit `None`, `False`, empty arrays, and empty dictionaries
are preserved. For example, `CustomerUpdate(name="Acme")` sends only `name`, while
`CustomerUpdate(description=None)` sends a null `description`.

Single-resource methods return Pydantic response models such as `TaxObject`.
The client uses Pydantic's v1 compatibility interface under Pydantic 2, matching the existing SDK.
Response models preserve additional server fields and are immutable. Decimal strings remain strings,
and date and timestamp strings retain their original precision.

Send decimal values as strings, such as `"12.5"`, and dates and timestamps as ISO 8601 strings.
Dictionary inputs must contain JSON-serializable values; convert `Decimal` and `datetime` objects to strings first.
Ordinary response enums accept unknown strings so new server values remain readable. Request enums and response discriminators remain strict.

To get only the fields returned by the server:

```python
attributes = tax.dict(by_alias=True, exclude_unset=True)
```

## Cursor pagination

```python
page = client.customers.find_all({"limit": 20, "include_total_count": True})
for customer in page["customers"]:
    print(customer.external_id)

next_cursor = page["meta"]["next_cursor"]
if next_cursor:
    next_page = client.customers.find_all({"limit": 20, "after": next_cursor})
```

Lists retain their response envelope as a dictionary. Records are typed response models, and `meta` is a dictionary.
Use either `after` or `before`, with `limit` to set the page size. V2 does not use `page` or `per_page`.
Treat cursors as opaque strings.

`total_count` is returned only when requested on the first page. `total_count_estimated` is present only for estimated counts.
Rate and rate-phase lists return their complete collections without pagination metadata.

## Filters and expansions

```python
page = client.customers.find_all(
    {
        "currencies": ["EUR", "USD"],
        "metadata": {"reference": "account-123"},
        "has_customer_type": False,
    }
)
customer = client.customers.find("customer-123", {"expands": ["taxes", "metadata"]})
```

Array keys accept either `currencies` or `currencies[]`; the client sends repeated bracketed query parameters.
Nested dictionaries use keys such as `metadata[reference]`. Query values set to `None` are omitted;
boolean values and empty strings are sent. Use only filters and expansions supported by the operation.
Unexpanded relationships have no entry in a response model's `__fields_set__`.

## Nested resources and actions

```python
filters = client.product_filters("storage").find_all({"limit": 20})
rates = client.rate_card_rates("storage-rates").find_all()
phases = client.plan_rate_phases("standard", "storage-rates").find_all()
invoices = client.customers.invoices("customer-123", {"limit": 20})

client.invoices.download_pdf("invoice-id")
client.invoices.retry_payment(
    "invoice-id",
    models.RetryInvoicePaymentInput(
        payment_method={"payment_method_id": "payment-method-id"},
    ),
)
client.payment_receipts.resend_email("receipt-id", {"to": ["billing@acme.example"]})
client.credit_notes.replace_metadata("credit-note-id", {"reference": "account-123"})
client.credit_notes.update_metadata("credit-note-id", {"team": "billing"})
client.credit_notes.destroy_metadata_key("credit-note-id", "reference")

events = client.events.create_batch(
    [
        models.EventInput(
            transaction_id="transaction-123",
            code="storage",
            external_contract_id="contract-123",
            properties={"gigabytes": "12.5"},
        ),
    ]
)
```

Parent and child identifiers are encoded as individual path segments, including periods in metadata keys.
Metadata methods accept the metadata dictionary directly. `replace_metadata` replaces all keys;
`update_metadata` and `patch_metadata` merge keys.
`create_batch` accepts event attributes and returns a list of event models.
Actions with empty response bodies return `None`.

## Draft contracts

Create a draft to prepare a contract without starting billing. A draft requires a start timestamp.
Publish it when it is ready for billing.

```python
contract = client.contracts.create(
    models.ContractCreate(
        external_id="contract-123",
        code="initial",
        external_customer_id="customer-123",
        status="draft",
        started_at="2027-01-01T00:00:00Z",
    )
)
contract = client.contracts.publish("contract-123", options={"expands": ["applied_rate_cards"]})
```

A contract code is required on creation and cannot be changed. Pass `contract_code` in `options`
when several contracts share the external ID, including canceled and terminated contracts.
The selector is optional when the external ID identifies a single contract. It applies to contract
retrieval, updates, termination, publishing, current usage, and nested rate cards and phases.

```python
client.contracts.update(
    models.ContractUpdate(name="Updated contract"), "contract-123", options={"contract_code": "initial"}
)
client.contract_applied_rate_cards("contract-123").find_all({"contract_code": "initial"})
```

Use `client.contracts.find_all({"status": ["draft"]})` to list drafts.

## Webhook signing keys

New webhook endpoints use Standard Webhooks signing. Pass `options` by keyword to request
signing keys when creating or updating an endpoint.

```python
endpoint = client.webhook_endpoints.create(
    models.WebhookEndpointCreate(webhook_url="https://example.com/webhooks/lago"),
    options={"expands": ["signing_keys"]},
)
signing_key = endpoint.signing_keys[0].secret_key
```

The `find`, `update`, and `patch` methods also support signing-key expansions.
Signing secrets remain accessible through `secret_key` and explicit serialization, but are omitted when printing models.
Retrieving signing keys requires webhook endpoint write permission. List and delete operations do not support expansions.

## Errors, retries, and timeouts

```python
import httpx

from lago_python_client.v2 import ApiError, RateLimitError, ResponseDecodeError

try:
    client.taxes.find("vat", timeout=httpx.Timeout(5.0))
except RateLimitError as error:
    print(error.reset)
except ResponseDecodeError as error:
    print("Could not decode the response", error.status_code, error.url)
except ApiError as error:
    print(error.status_code, error.code)
    for detail in error.details:
        print(detail["field"], detail["code"], detail["meta"])
```

`ApiError` inherits from the existing `LagoApiError`. `RateLimitError` inherits from both the v2 `ApiError`
and the existing `LagoRateLimitError`. Errors retain the response body, headers, URL, and HTTP status.
`ResponseDecodeError` inherits from `ApiError` and indicates that a successful HTTP response could not be decoded.
It retains the raw response text in `response`, the HTTP status, URL, and headers, and chains the original parsing exception.
The client does not retry decoding failures. A create may already have succeeded; check the record before retrying.

Structured error bodies expose `code` and the `details` array. Rate-limit errors also expose `limit`, `remaining`, and `reset`.

HTTP 429 responses are retried up to three times by default. Configure this with `max_retries`,
`retry_on_rate_limit`, and `on_rate_limit_info`, as in the v1 client. Resource methods accept a `timeout`
argument, which defaults to 10 seconds.

## Supported resources

The client exposes taxes, product categories, products, product filters, rate cards and rates,
catalog plans, plan and contract applied rate cards and phases, contracts, invoices, fees, payments,
payment requests, payment receipts, credit notes, customers, organizations, billing entities,
billable metrics, events, activity logs, API logs, security logs, and webhook endpoints.
`catalog_plans` is an alias for `plans`.

The classes under `lago_python_client/v2/resources/` list all supported methods with typed signatures.
Only operations present in the pinned v2 specification are exposed.

## Testing

Run the v2 unit tests:

```bash
python -m pip install '.[test,lint]'
python -m pytest tests/v2
```

## Features, entitlements, wallets, and alerts

```python
client.features.find("analytics", {"expands": ["privileges"]})
client.feature_privileges("analytics").find_all()
client.plan_entitlements("standard").create(
    {"feature_code": "analytics", "values": [{"privilege_code": "seats", "value": 10}]}
)
client.plan_entitlements("standard").find_all({"limit": 20})
client.contract_entitlements("contract-123").patch_value(
    {"value": 20}, "analytics", "seats", options={"contract_code": "annual"}
)
wallet = client.contract_wallets("contract-123").create(
    models.ContractWalletCreate(code="prepaid", currency="USD"),
    options={"contract_code": "annual"},
)
client.contract_wallet_transactions("contract-123", "prepaid").find_all({"contract_code": "annual"})
```

Entitlement `create` grants one feature with its privilege values. `update_value`, `patch_value` and `destroy_value` change the value of one privilege. A contract value of `None` removes the plan value for that contract.

Plan and contract wallets support create, retrieve, update, and delete operations. Wallet transactions are read-only.
Wallet operations require catalog wallets to be enabled for the organization.
Contract alerts and plan/contract wallet alerts have separate resource accessors. Contract usage alerts monitor all contract versions sharing an external identifier; they do not accept `contract_code`.

A contract alert measures the current billing period of each rate card by default (`contract_interval`). Set `window` to `lifetime` to measure usage since the start of the contract, including the customer's earlier contracts with the same external identifier, without a reset at renewal. The window cannot change after creation.

```python
client.contract_alerts("contract-123").create(
    models.ContractAlertCreate(
        code="lifetime_usage",
        alert_type="usage_amount",
        scope=[],
        window={"type": "lifetime"},
        thresholds=[{"value": "1000"}],
    )
)
```

Privilege and wallet-alert lists return the complete collection without cursor metadata. Wallet, transaction, feature, contract-alert, plan entitlement and contract entitlement lists use cursor pagination.

Current usage contains totals for each rate card and a `segments` array with each segment's pricing, units, amount, and timestamps.
Applied contract rate cards accept `billing_scope` (`cycle` or `segment`).
