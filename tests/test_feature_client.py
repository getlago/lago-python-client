import os
from urllib.parse import urlencode

import pytest
from pytest_httpx import HTTPXMock

from lago_python_client.client import Client
from lago_python_client.exceptions import LagoApiError
from lago_python_client.models.feature import Feature, FeaturePrivilege, FeaturePrivileges, Features


def feature_object():
    return Feature(
        code="seats",
        name="Number of seats",
        description="Number of users of the account",
        privileges=FeaturePrivileges(
            __root__=[
                FeaturePrivilege(code="max", name="Maximum", value_type="integer", config=None),
                FeaturePrivilege(
                    code="provider",
                    name="SSO Provider",
                    value_type="select",
                    config={"select_options": ["google", "okta"]},
                ),
            ]
        ),
    )


def mock_response(fixture_path):
    this_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(this_dir, fixture_path)

    with open(data_path, "rb") as feature_response:
        return feature_response.read()


def test_valid_create_feature_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/features",
        content=mock_response("fixtures/feature.json"),
    )
    response = client.features.create(feature_object())

    assert response.code == "seats"
    assert response.name == "Number of seats"
    assert response.privileges.__root__[0].code == "max"


def test_invalid_create_feature_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")

    httpx_mock.add_response(
        method="POST",
        url="https://api.getlago.com/api/v1/features",
        status_code=401,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.features.create(feature_object())


def test_valid_update_feature_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    code = "seats"

    httpx_mock.add_response(
        method="PUT",
        url="https://api.getlago.com/api/v1/features/" + code,
        content=mock_response("fixtures/feature.json"),
    )
    response = client.features.update(feature_object(), code)

    assert response.code == code
    assert response.name == "Number of seats"


def test_invalid_update_feature_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    code = "invalid"

    httpx_mock.add_response(
        method="PUT",
        url="https://api.getlago.com/api/v1/features/" + code,
        status_code=401,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.features.update(feature_object(), code)


def test_valid_find_feature_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    code = "seats"

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/features/" + code,
        content=mock_response("fixtures/feature.json"),
    )
    response = client.features.find(code)

    assert response.code == code
    assert response.privileges.__root__[1].config["select_options"] == ["google", "okta"]


def test_invalid_find_feature_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    code = "invalid"

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/features/" + code,
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.features.find(code)


def test_valid_destroy_feature_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    code = "seats"

    httpx_mock.add_response(
        method="DELETE",
        url="https://api.getlago.com/api/v1/features/" + code,
        content=mock_response("fixtures/feature.json"),
    )
    response = client.features.destroy(code)

    assert response.code == code


def test_invalid_destroy_feature_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")
    code = "invalid"

    httpx_mock.add_response(
        method="DELETE",
        url="https://api.getlago.com/api/v1/features/" + code,
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.features.destroy(code)


def test_valid_find_all_features_request(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/features",
        content=mock_response("fixtures/feature_index.json"),
    )
    response = client.features.find_all()

    assert response["features"][0].code == "seats"
    assert response["meta"]["current_page"] == 1


def test_valid_find_all_features_request_with_options(httpx_mock: HTTPXMock):
    client = Client(api_key="886fe239-927d-4072-ab72-6dd345e8dd0d")
    options = {"per_page": 1, "page": 1}

    httpx_mock.add_response(
        method="GET",
        url=f"https://api.getlago.com/api/v1/features?{urlencode(options)}",
        content=mock_response("fixtures/feature_index.json"),
    )
    response = client.features.find_all(options)

    assert response["features"][1].code == "root"
    assert response["meta"]["current_page"] == 1


def test_invalid_find_all_features_request(httpx_mock: HTTPXMock):
    client = Client(api_key="invalid")

    httpx_mock.add_response(
        method="GET",
        url="https://api.getlago.com/api/v1/features",
        status_code=404,
        content=b"",
    )

    with pytest.raises(LagoApiError):
        client.features.find_all()


def test_features_list_model_serialization():
    features = Features(__root__=[feature_object()])

    assert features.dict()["__root__"][0]["code"] == "seats"
