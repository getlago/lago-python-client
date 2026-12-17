import os

import pytest
from pytest_httpx import HTTPXMock

from lago_python_client.client import Client
from lago_python_client.exceptions import LagoApiError
from lago_python_client.models.entitlement import Entitlements


def entitlements_object():
    return Entitlements(
        __root__={
            "seats": {"max": 20, "max_admins": 10, "root": False},
            "sso": {"provider": "okta"},
        }
    )


def mock_response(fixture_path):
    this_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(this_dir, fixture_path)

    with open(data_path, "rb") as entitlement_response:
        return entitlement_response.read()


def test_valid_create_plan_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    plan_code = "startup"

    httpx_mock.add_response(
        method="POST",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements",
        content=mock_response("fixtures/plan_entitlements.json"),
    )
    response = client.plan_entitlements.create(plan_code, entitlements_object())

    assert response["entitlements"][0].code == "seats"
    assert response["entitlements"][0].privileges.__root__[0].value == 10
    assert response["entitlements"][1].code == "root"


def test_invalid_create_plan_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    plan_code = "startup"

    httpx_mock.add_response(
        method="POST",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements",
        status_code=401,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.plan_entitlements.create(plan_code, entitlements_object())


def test_valid_find_all_plan_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    plan_code = "startup"

    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements",
        content=mock_response("fixtures/plan_entitlements.json"),
    )
    response = client.plan_entitlements.find_all(plan_code)

    assert response["entitlements"][0].code == "seats"
    assert response["entitlements"][0].privileges.__root__[0].value == 10


def test_invalid_find_all_plan_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    plan_code = "startup"

    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements",
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.plan_entitlements.find_all(plan_code)


def test_valid_find_plan_entitlement_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    plan_code = "startup"
    feature_code = "seats"

    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements/{feature_code}",
        content=mock_response("fixtures/plan_entitlement.json"),
    )
    response = client.plan_entitlements.find(plan_code, feature_code)

    assert response.code == feature_code
    assert response.privileges.__root__[1].value == "google"


def test_invalid_find_plan_entitlement_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    plan_code = "startup"
    feature_code = "invalid"

    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements/{feature_code}",
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.plan_entitlements.find(plan_code, feature_code)


def test_valid_update_plan_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    plan_code = "startup"

    httpx_mock.add_response(
        method="PATCH",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements",
        content=mock_response("fixtures/plan_entitlements.json"),
    )
    response = client.plan_entitlements.update(plan_code, entitlements_object())

    assert response["entitlements"][0].code == "seats"
    assert response["entitlements"][0].privileges.__root__[0].value == 10


def test_invalid_update_plan_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    plan_code = "startup"

    httpx_mock.add_response(
        method="PATCH",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements",
        status_code=401,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.plan_entitlements.update(plan_code, entitlements_object())


def test_valid_destroy_plan_entitlement_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    plan_code = "startup"
    feature_code = "seats"

    httpx_mock.add_response(
        method="DELETE",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements/{feature_code}",
        content=mock_response("fixtures/plan_entitlement.json"),
    )
    response = client.plan_entitlements.destroy(plan_code, feature_code)

    assert response.code == feature_code


def test_invalid_destroy_plan_entitlement_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    plan_code = "startup"
    feature_code = "invalid"

    httpx_mock.add_response(
        method="DELETE",
        url=f"https://api.getlago.com/api/v1/plans/{plan_code}/entitlements/{feature_code}",
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.plan_entitlements.destroy(plan_code, feature_code)


def test_valid_find_all_subscription_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    external_id = "sub_id"

    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v1/subscriptions/{external_id}/entitlements",
        content=mock_response("fixtures/subscription_entitlements.json"),
    )
    response = client.subscription_entitlements.find_all(external_id)

    assert response["entitlements"][0].code == "seats"
    assert response["entitlements"][0].privileges.__root__[0].plan_value == 10
    assert response["entitlements"][0].privileges.__root__[0].override_value == 15


def test_invalid_find_all_subscription_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    external_id = "sub_id"

    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v1/subscriptions/{external_id}/entitlements",
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.subscription_entitlements.find_all(external_id)


def test_valid_find_subscription_entitlement_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    external_id = "sub_id"
    feature_code = "seats"

    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v1/subscriptions/{external_id}/entitlements/{feature_code}",
        content=mock_response("fixtures/subscription_entitlement.json"),
    )
    response = client.subscription_entitlements.find(external_id, feature_code)

    assert response.code == feature_code
    assert response.overrides == {"max": 15}


def test_invalid_find_subscription_entitlement_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    external_id = "sub_id"
    feature_code = "invalid"

    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v1/subscriptions/{external_id}/entitlements/{feature_code}",
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.subscription_entitlements.find(external_id, feature_code)


def test_valid_update_subscription_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    external_id = "sub_id"

    httpx_mock.add_response(
        method="PATCH",
        url=f"https://api.getlago.com/api/v1/subscriptions/{external_id}/entitlements",
        content=mock_response("fixtures/subscription_entitlements.json"),
    )
    response = client.subscription_entitlements.update(external_id, entitlements_object())

    assert response["entitlements"][0].code == "seats"
    assert response["entitlements"][0].overrides == {"max": 15}


def test_invalid_update_subscription_entitlements_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    external_id = "sub_id"

    httpx_mock.add_response(
        method="PATCH",
        url=f"https://api.getlago.com/api/v1/subscriptions/{external_id}/entitlements",
        status_code=401,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.subscription_entitlements.update(external_id, entitlements_object())


def test_valid_destroy_subscription_entitlement_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    external_id = "sub_id"
    feature_code = "seats"

    httpx_mock.add_response(
        method="DELETE",
        url=f"https://api.getlago.com/api/v1/subscriptions/{external_id}/entitlements/{feature_code}",
        content=mock_response("fixtures/subscription_entitlement.json"),
    )
    response = client.subscription_entitlements.destroy(external_id, feature_code)

    assert response.code == feature_code


def test_invalid_destroy_subscription_entitlement_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    external_id = "sub_id"
    feature_code = "invalid"

    httpx_mock.add_response(
        method="DELETE",
        url=f"https://api.getlago.com/api/v1/subscriptions/{external_id}/entitlements/{feature_code}",
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.subscription_entitlements.destroy(external_id, feature_code)


def test_entitlements_model_serialization():
    entitlements = entitlements_object()

    assert entitlements.dict()["__root__"]["seats"] == {"max": 20, "max_admins": 10, "root": False}
    assert entitlements.dict()["__root__"]["sso"] == {"provider": "okta"}
