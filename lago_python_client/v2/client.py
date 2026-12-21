"""Client for the native API v2 endpoints."""

from typing import Optional

from lago_python_client.services.rate_limit import RateLimitCallback, RateLimitRetryConfig
from lago_python_client.services.request import make_api_base_url

from .resources.activity_log import ActivityLogClient
from .resources.api_log import ApiLogClient
from .resources.billable_metric import BillableMetricClient
from .resources.billing_entity import BillingEntityClient
from .resources.catalog_plan import CatalogPlanClient
from .resources.contract import ContractClient
from .resources.contract_alert import ContractAlertClient
from .resources.contract_applied_rate_card import ContractAppliedRateCardClient
from .resources.contract_entitlement import ContractEntitlementClient
from .resources.contract_rate_phase import ContractRatePhaseClient
from .resources.contract_wallet import ContractWalletClient
from .resources.contract_wallet_alert import ContractWalletAlertClient
from .resources.contract_wallet_transaction import ContractWalletTransactionClient
from .resources.credit_note import CreditNoteClient
from .resources.customer import CustomerClient
from .resources.event import EventClient
from .resources.feature import FeatureClient
from .resources.feature_privilege import FeaturePrivilegeClient
from .resources.fee import FeeClient
from .resources.invoice import InvoiceClient
from .resources.organization import OrganizationClient
from .resources.payment import PaymentClient
from .resources.payment_receipt import PaymentReceiptClient
from .resources.payment_request import PaymentRequestClient
from .resources.plan_applied_rate_card import PlanAppliedRateCardClient
from .resources.plan_entitlement import PlanEntitlementClient
from .resources.plan_rate_phase import PlanRatePhaseClient
from .resources.plan_wallet import PlanWalletClient
from .resources.plan_wallet_alert import PlanWalletAlertClient
from .resources.product import ProductClient
from .resources.product_category import ProductCategoryClient
from .resources.product_filter import ProductFilterClient
from .resources.rate_card import RateCardClient
from .resources.rate_card_rate import RateCardRateClient
from .resources.security_log import SecurityLogClient
from .resources.tax import TaxClient
from .resources.webhook_endpoint import WebhookEndpointClient

OPENAPI_REVISION = "7991669dbcb1b97b6fa841b1e8114efe97d0a9b3"


class Client:
    BASE_URL = "https://api.getlago.com/"
    API_PATH = "api/v2/"

    def __init__(
        self,
        api_key: str = "",
        api_url: str = "",
        max_retries: int = 3,
        retry_on_rate_limit: bool = True,
        on_rate_limit_info: Optional[RateLimitCallback] = None,
    ):
        self.api_key = api_key
        self.api_url = api_url
        self.rate_limit_retry_config = RateLimitRetryConfig(
            max_retries=max_retries, retry_on_rate_limit=retry_on_rate_limit, on_rate_limit_info=on_rate_limit_info
        )

    @property
    def base_api_url(self) -> str:
        return make_api_base_url(self.api_url or self.BASE_URL, self.API_PATH)

    @property
    def taxes(self) -> TaxClient:
        return TaxClient(self)

    @property
    def product_categories(self) -> ProductCategoryClient:
        return ProductCategoryClient(self)

    @property
    def products(self) -> ProductClient:
        return ProductClient(self)

    def product_filters(self, product_code: str) -> ProductFilterClient:
        return ProductFilterClient(self, product_code=product_code)

    @property
    def rate_cards(self) -> RateCardClient:
        return RateCardClient(self)

    def rate_card_rates(self, rate_card_code: str) -> RateCardRateClient:
        return RateCardRateClient(self, rate_card_code=rate_card_code)

    @property
    def plans(self) -> CatalogPlanClient:
        return CatalogPlanClient(self)

    def plan_applied_rate_cards(self, plan_code: str) -> PlanAppliedRateCardClient:
        return PlanAppliedRateCardClient(self, plan_code=plan_code)

    def plan_rate_phases(self, plan_code: str, applied_rate_card_code: str) -> PlanRatePhaseClient:
        return PlanRatePhaseClient(self, plan_code=plan_code, applied_rate_card_code=applied_rate_card_code)

    def contract_applied_rate_cards(self, contract_external_id: str) -> ContractAppliedRateCardClient:
        return ContractAppliedRateCardClient(self, contract_external_id=contract_external_id)

    def contract_rate_phases(self, contract_external_id: str, applied_rate_card_code: str) -> ContractRatePhaseClient:
        return ContractRatePhaseClient(
            self, contract_external_id=contract_external_id, applied_rate_card_code=applied_rate_card_code
        )

    @property
    def contracts(self) -> ContractClient:
        return ContractClient(self)

    @property
    def invoices(self) -> InvoiceClient:
        return InvoiceClient(self)

    @property
    def fees(self) -> FeeClient:
        return FeeClient(self)

    @property
    def payments(self) -> PaymentClient:
        return PaymentClient(self)

    @property
    def payment_requests(self) -> PaymentRequestClient:
        return PaymentRequestClient(self)

    @property
    def payment_receipts(self) -> PaymentReceiptClient:
        return PaymentReceiptClient(self)

    @property
    def credit_notes(self) -> CreditNoteClient:
        return CreditNoteClient(self)

    @property
    def customers(self) -> CustomerClient:
        return CustomerClient(self)

    @property
    def organizations(self) -> OrganizationClient:
        return OrganizationClient(self)

    @property
    def billing_entities(self) -> BillingEntityClient:
        return BillingEntityClient(self)

    @property
    def billable_metrics(self) -> BillableMetricClient:
        return BillableMetricClient(self)

    @property
    def events(self) -> EventClient:
        return EventClient(self)

    @property
    def activity_logs(self) -> ActivityLogClient:
        return ActivityLogClient(self)

    @property
    def api_logs(self) -> ApiLogClient:
        return ApiLogClient(self)

    @property
    def security_logs(self) -> SecurityLogClient:
        return SecurityLogClient(self)

    @property
    def webhook_endpoints(self) -> WebhookEndpointClient:
        return WebhookEndpointClient(self)

    @property
    def features(self) -> FeatureClient:
        return FeatureClient(self)

    def feature_privileges(self, feature_code: str) -> FeaturePrivilegeClient:
        return FeaturePrivilegeClient(self, feature_code=feature_code)

    def plan_wallets(self, plan_code: str) -> PlanWalletClient:
        return PlanWalletClient(self, plan_code=plan_code)

    def contract_wallets(self, contract_external_id: str) -> ContractWalletClient:
        return ContractWalletClient(self, contract_external_id=contract_external_id)

    def contract_wallet_transactions(
        self, contract_external_id: str, wallet_code: str
    ) -> ContractWalletTransactionClient:
        return ContractWalletTransactionClient(self, contract_external_id=contract_external_id, wallet_code=wallet_code)

    def plan_wallet_alerts(self, plan_code: str, wallet_code: str) -> PlanWalletAlertClient:
        return PlanWalletAlertClient(self, plan_code=plan_code, wallet_code=wallet_code)

    def contract_wallet_alerts(self, contract_external_id: str, wallet_code: str) -> ContractWalletAlertClient:
        return ContractWalletAlertClient(self, contract_external_id=contract_external_id, wallet_code=wallet_code)

    def contract_alerts(self, contract_external_id: str) -> ContractAlertClient:
        return ContractAlertClient(self, contract_external_id=contract_external_id)

    def plan_entitlements(self, plan_code: str) -> PlanEntitlementClient:
        return PlanEntitlementClient(self, plan_code=plan_code)

    def contract_entitlements(self, contract_external_id: str) -> ContractEntitlementClient:
        return ContractEntitlementClient(self, contract_external_id=contract_external_id)

    @property
    def catalog_plans(self) -> CatalogPlanClient:
        return self.plans
