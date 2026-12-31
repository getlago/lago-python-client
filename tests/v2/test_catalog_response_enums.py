from copy import deepcopy

import pytest

from lago_python_client.v2 import models
from lago_python_client.v2.base_client import serialize

from .test_contracts import SAMPLES


@pytest.mark.parametrize(
    "name,field,value",
    [
        ("ContractWalletTransactionObject", "reason", "future_reason"),
        ("ContractWalletObject", "tax_application", "future_tax_application"),
        ("FeaturePrivilegeObject", "value_type", "future_value_type"),
        ("AlertThresholdObject", "notify_on", ["future_notification"]),
        ("ContractAlertWindowObject", "type", "future_window"),
    ],
)
def test_catalog_response_models_preserve_unknown_ordinary_enum_values(name, field, value):
    body = deepcopy(SAMPLES[name])
    body[field] = value
    result = getattr(models, name).parse_obj(body)
    assert getattr(result, field) == value
    assert serialize(result) == body


def test_wallet_selector_discriminators_remain_strict():
    with pytest.raises(ValueError, match="type"):
        models.CatalogWalletAppliesToObject.parse_obj(
            {"include": [{"type": "future_selector", "code": "api_requests", "with_product_filters": False}]}
        )
    with pytest.raises(ValueError, match="with_product_filters"):
        models.CatalogWalletAppliesToObject.parse_obj({"include": [{"type": "product", "code": "api_requests"}]})

    selectors = [
        {"type": "fee_type", "code": "future_fee_type"},
        {"type": "product", "code": "api_requests", "with_product_filters": False},
    ]
    parsed = models.CatalogWalletAppliesToObject.parse_obj({"include": selectors})
    assert isinstance(parsed.include[0], models.CatalogWalletSelectorObjectVariant1)
    assert isinstance(parsed.include[1], models.CatalogWalletSelectorObjectVariant3)
    assert serialize(parsed) == {"include": selectors}


def test_contract_alert_scope_discriminators_remain_strict():
    body = deepcopy(SAMPLES["ContractAlertObject"])
    body["scope"] = [{"type": "future_scope", "product_code": "api_requests", "with_product_filters": False}]
    with pytest.raises(ValueError, match="type"):
        models.ContractAlertObject.parse_obj(body)

    body["scope"] = [
        {"type": "contract", "product_code": "api_requests", "product_filter_codes": ["eu"]},
        {"type": "contract", "product_code": "api_requests", "with_product_filters": False},
    ]
    parsed = models.ContractAlertObject.parse_obj(body)
    assert isinstance(parsed.scope[0], models.ContractAlertScopeObjectVariant1)
    assert isinstance(parsed.scope[1], models.ContractAlertScopeObjectVariant2)
    assert serialize(parsed) == body


def test_catalog_request_enums_remain_strict():
    with pytest.raises(ValueError, match="value_type"):
        models.FeaturePrivilegeCreate(code="seats", value_type="future_value_type")
    with pytest.raises(ValueError, match="type"):
        models.CatalogWalletSelectorInput(type="future_selector", code="api_requests")
    with pytest.raises(ValueError, match="type"):
        models.ContractAlertWindowInput(type="future_window")
