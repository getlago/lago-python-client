import pytest

from lago_python_client.v2 import models
from lago_python_client.v2.base_client import serialize


@pytest.mark.parametrize("model", [models.BillableMetricObject, models.BillableMetricEndpointObject])
@pytest.mark.parametrize("aggregation_type", ["custom_agg", "future_aggregation"])
def test_response_models_accept_legacy_and_unknown_aggregation_types(model, aggregation_type):
    metric = model.parse_obj(
        {
            "lago_id": "1a901a90-1a90-1a90-1a90-1a901a901a90",
            "name": "Legacy metric",
            "code": "legacy",
            "description": None,
            "aggregation_type": aggregation_type,
            "weighted_interval": None,
            "recurring": False,
            "rounding_function": None,
            "rounding_precision": None,
            "field_name": None,
            "expression": None,
            "created_at": "2026-01-01T00:00:00.123456Z",
            "updated_at": "2026-01-01T00:00:00.123456Z",
            "deleted_at": None,
        }
    )
    assert metric.aggregation_type == aggregation_type


def test_input_models_reject_undocumented_aggregation_types():
    with pytest.raises(ValueError, match="aggregation_type"):
        models.BillableMetricCreate(name="Legacy metric", code="legacy", aggregation_type="custom_agg")


def test_printing_webhook_models_omits_signing_secrets_without_changing_serialization():
    secret = "whsec_fake_test_secret"
    body = {
        "webhook_endpoint": {
            "lago_id": "1a901a90-1a90-1a90-1a90-1a901a901a90",
            "name": "Billing events",
            "webhook_url": "https://billing.example/webhooks",
            "signature_algo": "standard_webhooks",
            "event_types": None,
            "created_at": "2026-01-01T00:00:00.123456Z",
            "updated_at": "2026-01-01T00:00:00.123456Z",
            "signing_keys": [
                {
                    "lago_id": "2a901a90-1a90-1a90-1a90-1a901a901a90",
                    "secret_key": secret,
                    "created_at": "2026-01-01T00:00:00.123456Z",
                }
            ],
        }
    }
    envelope = models.WebhookEndpoint.parse_obj(body)
    endpoint = envelope.webhook_endpoint
    key = endpoint.signing_keys[0]
    for model in [key, endpoint, envelope]:
        assert secret not in repr(model)
        assert secret not in str(model)
    assert key.secret_key == secret
    assert serialize(envelope) == body
