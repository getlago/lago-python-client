import httpx
import pytest
from pytest_httpx import HTTPXMock

from lago_python_client.client import Client
from lago_python_client.exceptions import LagoApiError
from lago_python_client.models.alert import Alert
from lago_python_client.models.event import Event
from lago_python_client.models.wallet import Wallet

DEFAULT = {"connect": 10.0, "read": 10.0, "write": 10.0, "pool": 10.0}
DISABLED = {"connect": None, "read": None, "write": None, "pool": None}

EVENT = Event(transaction_id="tx-1", code="api_calls", external_subscription_id="sub-1")
ALERT = Alert(code="alert-1", alert_type="current_usage_amount", thresholds=[])
WALLET = Wallet(name="Prepaid", rate_amount="1.0")

CALLS = {
    "events.create": lambda client, **kw: client.events.create(EVENT, **kw),
    "overdue_balances.find_all": lambda client, **kw: client.overdue_balances.find_all(**kw),
    "customers.wallets.create": lambda client, **kw: client.customers.wallets.create("cus", WALLET, **kw),
    "customers.wallets.update": lambda client, **kw: client.customers.wallets.update("cus", "w1", WALLET, **kw),
    "customers.wallets.destroy": lambda client, **kw: client.customers.wallets.destroy("cus", "w1", **kw),
    "customers.wallets.find": lambda client, **kw: client.customers.wallets.find("cus", "w1", **kw),
    "customers.wallets.find_all": lambda client, **kw: client.customers.wallets.find_all("cus", **kw),
    "subscriptions.alerts.create": lambda client, **kw: client.subscriptions.alerts.create("sub", ALERT, **kw),
    "subscriptions.alerts.update": lambda client, **kw: client.subscriptions.alerts.update("sub", "a1", ALERT, **kw),
    "subscriptions.alerts.destroy": lambda client, **kw: client.subscriptions.alerts.destroy("sub", "a1", **kw),
    "subscriptions.alerts.find": lambda client, **kw: client.subscriptions.alerts.find("sub", "a1", **kw),
    "subscriptions.alerts.find_all": lambda client, **kw: client.subscriptions.alerts.find_all("sub", **kw),
}


def send(httpx_mock: HTTPXMock, call, **kwargs):
    """Make one call and return the timeout httpx applied to the request."""
    httpx_mock.add_response(status_code=503, json={})
    with pytest.raises(LagoApiError):
        call(Client(api_key="test"), **kwargs)
    return httpx_mock.get_request().extensions["timeout"]


@pytest.mark.parametrize("call", CALLS.values(), ids=CALLS.keys())
def test_request_has_a_timeout_by_default(httpx_mock: HTTPXMock, call):
    assert send(httpx_mock, call) == DEFAULT


@pytest.mark.parametrize("call", CALLS.values(), ids=CALLS.keys())
def test_caller_timeout_is_used(httpx_mock: HTTPXMock, call):
    assert send(httpx_mock, call, timeout=httpx.Timeout(3.0))["read"] == 3.0


@pytest.mark.parametrize("call", CALLS.values(), ids=CALLS.keys())
def test_timeout_can_still_be_disabled(httpx_mock: HTTPXMock, call):
    assert send(httpx_mock, call, timeout=None) == DISABLED
