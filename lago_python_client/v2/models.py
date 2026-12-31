"""API v2 schemas from OpenAPI 7991669dbcb1b97b6fa841b1e8114efe97d0a9b3."""

from typing import Any, Dict, List, Literal, Optional, Union

from .base_model import Field, StrictBool, StrictFloat, StrictInt, StrictStr, V2Model, V2ResponseModel, root_validator

WebhookEventTypeEnum = Literal[
    "add_on.created",
    "add_on.updated",
    "add_on.deleted",
    "alert.resolved",
    "alert.triggered",
    "billable_metric.created",
    "billable_metric.updated",
    "billable_metric.deleted",
    "customer.created",
    "customer.updated",
    "customer.accounting_provider_created",
    "customer.accounting_provider_error",
    "customer.crm_provider_created",
    "customer.crm_provider_error",
    "customer.payment_provider_created",
    "customer.payment_provider_error",
    "customer.checkout_url_generated",
    "customer.tax_provider_error",
    "customer.vies_check",
    "credit_note.created",
    "credit_note.generated",
    "credit_note.refund_failure",
    "coupon.created",
    "coupon.updated",
    "coupon.deleted",
    "coupon.terminated",
    "dunning_campaign.finished",
    "event.error",
    "events.errors",
    "feature.created",
    "feature.updated",
    "feature.deleted",
    "fee.created",
    "fee.tax_provider_error",
    "invoice.created",
    "invoice.one_off_created",
    "invoice.paid_credit_added",
    "invoice.generated",
    "invoice.drafted",
    "invoice.ready_to_finalize",
    "invoice.voided",
    "invoice.deleted",
    "invoice.payment_dispute_lost",
    "invoice.payment_status_updated",
    "invoice.payment_overdue",
    "invoice.payment_failure",
    "invoice.resynced",
    "integration.provider_error",
    "order.created",
    "order.executed",
    "order_form.created",
    "order_form.signed",
    "order_form.expired",
    "order_form.voided",
    "payment.succeeded",
    "payment.requires_action",
    "payment_provider.error",
    "payment_receipt.created",
    "payment_receipt.generated",
    "payment_request.created",
    "payment_request.payment_failure",
    "payment_request.payment_status_updated",
    "plan.created",
    "plan.updated",
    "plan.deleted",
    "product_category.created",
    "product_category.updated",
    "product_category.deleted",
    "product.created",
    "product.updated",
    "product.deleted",
    "product_filter.created",
    "product_filter.updated",
    "product_filter.deleted",
    "rate_card.created",
    "rate_card.updated",
    "rate_card.deleted",
    "rate_card_rate.created",
    "rate_card_rate.updated",
    "rate_card_rate.deleted",
    "plan_rate_card.created",
    "plan_rate_card.updated",
    "plan_rate_card.deleted",
    "contract_rate_card.created",
    "contract_rate_card.updated",
    "contract_rate_card.deleted",
    "contract.created",
    "contract.updated",
    "contract.published",
    "contract.started",
    "contract.terminated",
    "contract.canceled",
    "quote.created",
    "quote.approved",
    "quote.voided",
    "subscription.canceled",
    "subscription.incomplete",
    "subscription.terminated",
    "subscription.started",
    "subscription.updated",
    "subscription.termination_alert",
    "subscription.trial_ended",
    "subscription.usage_threshold_reached",
    "wallet.created",
    "wallet.depleted_ongoing_balance",
    "wallet.terminated",
    "wallet.updated",
    "wallet_transaction.created",
    "wallet_transaction.updated",
    "wallet_transaction.payment_failure",
    "plan_entitlement.created",
    "plan_entitlement.updated",
    "plan_entitlement.deleted",
    "contract_entitlement.created",
    "contract_entitlement.updated",
    "contract_entitlement.deleted",
]
CatalogWalletSelectorObject = Union[
    "CatalogWalletSelectorObjectVariant1",
    "CatalogWalletSelectorObjectVariant2",
    "CatalogWalletSelectorObjectVariant3",
    "CatalogWalletSelectorObjectVariant4",
]
ContractAlertScopeObject = Union["ContractAlertScopeObjectVariant1", "ContractAlertScopeObjectVariant2"]


class TaxCreate(V2Model):
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    rate: Union[Union[StrictInt, StrictFloat], StrictStr] = Field(...)
    description: Optional[StrictStr] = None


class TaxUpdate(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    rate: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    description: Optional[StrictStr] = None


class ProductCategoryCreate(V2Model):
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None


class ProductCategoryUpdate(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None


class ProductCreate(V2Model):
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    product_type: Literal["metered", "fixed"] = Field(...)
    product_category_code: Optional[StrictStr] = None
    billable_metric_code: Optional[StrictStr] = None


class ProductUpdate(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    product_category_code: Optional[StrictStr] = None


class ProductFilterCreate(V2Model):
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    values: List["ProductFilterValueInput"] = Field(...)


class ProductFilterUpdate(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    values: Optional[List["ProductFilterValueInput"]] = None


class RateCardCreate(V2Model):
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = None
    currency: StrictStr = Field(...)
    billing_timing: Optional[Literal["arrears", "advance"]] = None
    proration: Optional[StrictBool] = None
    display_on_invoice: Optional[StrictBool] = None
    regroup_paid_fees: Optional[Literal["invoice"]] = None
    applied_pricing_unit_code: Optional[StrictStr] = None
    tax_codes: Optional[List[StrictStr]] = None
    product_code: StrictStr = Field(...)
    product_filter_code: Optional[StrictStr] = None
    rates: Optional[List["RateCardCreateRatesItem"]] = None


class RateCardCreateRatesItem(V2Model):
    code: StrictStr = Field(...)
    effective_from: StrictStr = Field(...)
    rate_model: Literal[
        "standard", "graduated", "package", "percentage", "volume", "graduated_percentage", "custom", "dynamic"
    ] = Field(...)
    rate_properties: Optional["RatePropertiesInput"] = None
    min_amount_cents: Optional[StrictInt] = None
    billing_interval_count: Optional[StrictInt] = None
    billing_interval_unit: Literal["day", "week", "month", "year"] = Field(...)
    applied_pricing_unit_conversion_rate: Optional[StrictStr] = None


class RateCardUpdate(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    currency: Optional[StrictStr] = None
    billing_timing: Optional[Literal["arrears", "advance"]] = None
    proration: Optional[StrictBool] = None
    display_on_invoice: Optional[StrictBool] = None
    regroup_paid_fees: Optional[Literal["invoice"]] = None
    applied_pricing_unit_code: Optional[StrictStr] = None
    tax_codes: Optional[List[StrictStr]] = None


class RateCardRateCreate(V2Model):
    code: StrictStr = Field(...)
    effective_from: StrictStr = Field(...)
    rate_model: Literal[
        "standard", "graduated", "package", "percentage", "volume", "graduated_percentage", "custom", "dynamic"
    ] = Field(...)
    rate_properties: Optional["RatePropertiesInput"] = None
    min_amount_cents: Optional[StrictInt] = None
    billing_interval_count: Optional[StrictInt] = None
    billing_interval_unit: Literal["day", "week", "month", "year"] = Field(...)
    applied_pricing_unit_conversion_rate: Optional[StrictStr] = None


class RateCardRateUpdate(V2Model):
    code: Optional[StrictStr] = None
    effective_from: Optional[StrictStr] = None
    rate_model: Optional[
        Literal["standard", "graduated", "package", "percentage", "volume", "graduated_percentage", "custom", "dynamic"]
    ] = None
    rate_properties: Optional["RatePropertiesInput"] = None
    min_amount_cents: Optional[StrictInt] = None
    billing_interval_count: Optional[StrictInt] = None
    billing_interval_unit: Optional[Literal["day", "week", "month", "year"]] = None
    applied_pricing_unit_conversion_rate: Optional[StrictStr] = None


class CatalogPlanCreate(V2Model):
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    currency: StrictStr = Field(...)
    tax_codes: Optional[List[StrictStr]] = None


class CatalogPlanUpdate(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    currency: Optional[StrictStr] = None
    tax_codes: Optional[List[StrictStr]] = None


class PlanAppliedRateCardCreate(V2Model):
    rate_card_code: StrictStr = Field(...)
    units: Optional[StrictStr] = None
    rate_phases: Optional[List["PlanAppliedRateCardCreateRatePhasesItem"]] = None


class PlanAppliedRateCardCreateRatePhasesItem(V2Model):
    code: StrictStr = Field(...)
    position: StrictInt = Field(...)
    name: Optional[StrictStr] = None
    billing_interval_cycle_count: Optional[StrictInt] = None
    rate_override: Optional["RateOverrideInput"] = None


class PlanAppliedRateCardUpdate(V2Model):
    units: Optional[StrictStr] = None


class RatePhaseCreate(V2Model):
    code: StrictStr = Field(...)
    position: Optional[StrictInt] = None
    name: Optional[StrictStr] = None
    billing_interval_cycle_count: Optional[StrictInt] = None
    rate_override: Optional["RateOverrideInput"] = None


class RatePhaseUpdate(V2Model):
    code: Optional[StrictStr] = None
    position: Optional[StrictInt] = None
    name: Optional[StrictStr] = None
    billing_interval_cycle_count: Optional[StrictInt] = None
    rate_override: Optional["RateOverrideInput"] = None


class ContractAppliedRateCardCreate(V2Model):
    rate_card_code: StrictStr = Field(...)
    units: Optional[StrictStr] = None
    rate_phases: Optional[List["ContractAppliedRateCardCreateRatePhasesItem"]] = None
    billing_anchor_date: Optional[StrictStr] = None
    billing_scope: Optional[Literal["cycle", "segment"]] = None


class ContractAppliedRateCardCreateRatePhasesItem(V2Model):
    code: StrictStr = Field(...)
    position: StrictInt = Field(...)
    name: Optional[StrictStr] = None
    billing_interval_cycle_count: Optional[StrictInt] = None
    rate_override: Optional["RateOverrideInput"] = None


class ContractAppliedRateCardUpdate(V2Model):
    units: Optional[StrictStr] = None
    billing_anchor_date: Optional[StrictStr] = None
    billing_scope: Optional[Literal["cycle", "segment"]] = None


class ContractCreate(V2Model):
    external_id: StrictStr = Field(...)
    code: StrictStr = Field(..., min_length=1)
    external_customer_id: StrictStr = Field(...)
    name: Optional[StrictStr] = None
    plan_code: Optional[StrictStr] = None
    status: Optional[Literal["draft"]] = None
    billing_anchor_date: Optional[StrictStr] = None
    started_at: Optional[StrictStr] = None
    ended_at: Optional[StrictStr] = None
    consolidate_invoice: Optional[StrictBool] = None
    purchase_order_number: Optional[StrictStr] = None
    invoice_custom_section: Optional["ContractCreateInvoiceCustomSection"] = None


class ContractCreateInvoiceCustomSection(V2Model):
    skip_invoice_custom_sections: Optional[StrictBool] = None
    invoice_custom_section_codes: Optional[List[StrictStr]] = None


class ContractUpdate(V2Model):
    name: Optional[StrictStr] = None
    status: Optional[Literal["draft", "pending", "active"]] = None
    plan_code: Optional[StrictStr] = None
    billing_anchor_date: Optional[StrictStr] = None
    started_at: Optional[StrictStr] = None
    ended_at: Optional[StrictStr] = None
    consolidate_invoice: Optional[StrictBool] = None
    purchase_order_number: Optional[StrictStr] = None
    invoice_custom_section: Optional["ContractUpdateInvoiceCustomSection"] = None


class ContractUpdateInvoiceCustomSection(V2Model):
    skip_invoice_custom_sections: Optional[StrictBool] = None
    invoice_custom_section_codes: Optional[List[StrictStr]] = None


class InvoiceUpdate(V2Model):
    payment_status: Optional[Literal["pending", "succeeded", "failed"]] = None


class FeeUpdate(V2Model):
    payment_status: Optional[Literal["pending", "succeeded", "failed", "refunded"]] = None


class PaymentCreate(V2Model):
    invoice_id: StrictStr = Field(...)
    amount_cents: StrictInt = Field(...)
    reference: StrictStr = Field(...)
    paid_at: Optional[StrictStr] = None


class PaymentRequestCreate(V2Model):
    external_customer_id: StrictStr = Field(...)
    lago_invoice_ids: List[StrictStr] = Field(...)
    email: Optional[StrictStr] = None
    payment_method: Optional["PaymentMethodSelectionInput"] = None


class CreditNoteCreate(V2Model):
    invoice_id: StrictStr = Field(...)
    reason: Optional[
        Literal[
            "duplicated_charge",
            "product_unsatisfactory",
            "order_change",
            "order_cancellation",
            "fraudulent_charge",
            "other",
        ]
    ] = None
    description: Optional[StrictStr] = None
    credit_amount_cents: Optional[StrictInt] = None
    refund_amount_cents: Optional[StrictInt] = None
    offset_amount_cents: Optional[StrictInt] = None
    metadata: Optional[Dict[str, Optional[StrictStr]]] = None
    items: List["CreditNoteItemInput"] = Field(...)


class CreditNoteUpdate(V2Model):
    refund_status: Optional[Literal["pending", "succeeded", "failed"]] = None
    metadata: Optional[Dict[str, Optional[StrictStr]]] = None


class CreditNoteEstimate(V2Model):
    invoice_id: StrictStr = Field(...)
    items: List["CreditNoteItemInput"] = Field(...)


class CustomerCreate(V2Model):
    external_id: StrictStr = Field(...)
    name: Optional[StrictStr] = None
    firstname: Optional[StrictStr] = None
    lastname: Optional[StrictStr] = None
    customer_type: Optional[Literal["company", "individual"]] = None
    account_type: Optional[Literal["customer", "partner"]] = None
    email: Optional[StrictStr] = None
    phone: Optional[StrictStr] = None
    url: Optional[StrictStr] = None
    logo_url: Optional[StrictStr] = None
    address_line1: Optional[StrictStr] = None
    address_line2: Optional[StrictStr] = None
    city: Optional[StrictStr] = None
    state: Optional[StrictStr] = None
    zipcode: Optional[StrictStr] = None
    country: Optional[StrictStr] = None
    legal_name: Optional[StrictStr] = None
    legal_number: Optional[StrictStr] = None
    tax_identification_number: Optional[StrictStr] = None
    currency: Optional[StrictStr] = None
    timezone: Optional[StrictStr] = None
    finalize_zero_amount_invoice: Optional[Literal["inherit", "skip", "finalize"]] = None
    skip_invoice_custom_sections: Optional[StrictBool] = None
    external_salesforce_id: Optional[StrictStr] = None
    billing_entity_code: Optional[StrictStr] = None
    invoice_grace_period: Optional[StrictInt] = None
    payment_provider: Optional[StrictStr] = None
    payment_provider_code: Optional[StrictStr] = None
    provider_customer_id: Optional[StrictStr] = None
    provider_payment_methods: Optional[List[StrictStr]] = None
    document_locale: Optional[StrictStr] = None
    periodic_invoice_issuing_date_anchor: Optional[Literal["current_period_end", "next_period_start"]] = None
    periodic_invoice_issuing_date_adjustment: Optional[Literal["keep_anchor", "align_with_finalization_date"]] = None
    sync: Optional[StrictBool] = None
    sync_with_provider: Optional[StrictBool] = None
    shipping_address: Optional["ShippingAddressInput"] = None
    tax_codes: Optional[List[StrictStr]] = None
    invoice_custom_section_codes: Optional[List[StrictStr]] = None
    metadata: Optional[List[Union["CustomerCreateMetadataItemVariant1", Any]]] = None
    integration_customers: Optional[List["CustomerCreateIntegrationCustomersItem"]] = None


class CustomerCreateMetadataItemVariant1(V2Model):
    id: StrictStr = Field(...)


class CustomerCreateIntegrationCustomersItem(V2Model):
    id: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    external_customer_id: Optional[StrictStr] = None
    integration_type: Literal["netsuite", "okta", "anrok", "avalara", "xero", "quickbooks", "hubspot", "salesforce"] = (
        Field(...)
    )
    integration_code: Optional[StrictStr] = None
    subsidiary_id: Optional[StrictStr] = None
    sync_with_provider: Optional[StrictBool] = None
    targeted_object: Optional[StrictStr] = None


class CustomerUpdate(V2Model):
    external_id: Optional[StrictStr] = None
    name: Optional[StrictStr] = None
    firstname: Optional[StrictStr] = None
    lastname: Optional[StrictStr] = None
    customer_type: Optional[Literal["company", "individual"]] = None
    account_type: Optional[Literal["customer", "partner"]] = None
    email: Optional[StrictStr] = None
    phone: Optional[StrictStr] = None
    url: Optional[StrictStr] = None
    logo_url: Optional[StrictStr] = None
    address_line1: Optional[StrictStr] = None
    address_line2: Optional[StrictStr] = None
    city: Optional[StrictStr] = None
    state: Optional[StrictStr] = None
    zipcode: Optional[StrictStr] = None
    country: Optional[StrictStr] = None
    legal_name: Optional[StrictStr] = None
    legal_number: Optional[StrictStr] = None
    tax_identification_number: Optional[StrictStr] = None
    currency: Optional[StrictStr] = None
    timezone: Optional[StrictStr] = None
    finalize_zero_amount_invoice: Optional[Literal["inherit", "skip", "finalize"]] = None
    skip_invoice_custom_sections: Optional[StrictBool] = None
    external_salesforce_id: Optional[StrictStr] = None
    billing_entity_code: Optional[StrictStr] = None
    invoice_grace_period: Optional[StrictInt] = None
    payment_provider: Optional[StrictStr] = None
    payment_provider_code: Optional[StrictStr] = None
    provider_customer_id: Optional[StrictStr] = None
    provider_payment_methods: Optional[List[StrictStr]] = None
    document_locale: Optional[StrictStr] = None
    periodic_invoice_issuing_date_anchor: Optional[Literal["current_period_end", "next_period_start"]] = None
    periodic_invoice_issuing_date_adjustment: Optional[Literal["keep_anchor", "align_with_finalization_date"]] = None
    sync: Optional[StrictBool] = None
    sync_with_provider: Optional[StrictBool] = None
    shipping_address: Optional["ShippingAddressInput"] = None
    tax_codes: Optional[List[StrictStr]] = None
    invoice_custom_section_codes: Optional[List[StrictStr]] = None
    metadata: Optional[List[Union["CustomerUpdateMetadataItemVariant1", Any]]] = None
    integration_customers: Optional[List["CustomerUpdateIntegrationCustomersItem"]] = None


class CustomerUpdateMetadataItemVariant1(V2Model):
    id: StrictStr = Field(...)


class CustomerUpdateIntegrationCustomersItem(V2Model):
    id: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    external_customer_id: Optional[StrictStr] = None
    integration_type: Literal["netsuite", "okta", "anrok", "avalara", "xero", "quickbooks", "hubspot", "salesforce"] = (
        Field(...)
    )
    integration_code: Optional[StrictStr] = None
    subsidiary_id: Optional[StrictStr] = None
    sync_with_provider: Optional[StrictBool] = None
    targeted_object: Optional[StrictStr] = None


class OrganizationUpdate(V2Model):
    email: Optional[StrictStr] = None
    slug: Optional[StrictStr] = None


class BillingEntityCreate(V2Model):
    code: StrictStr = Field(...)
    name: StrictStr = Field(...)
    default_currency: Optional[StrictStr] = None
    country: Optional[StrictStr] = None
    address_line1: Optional[StrictStr] = None
    address_line2: Optional[StrictStr] = None
    phone: Optional[StrictStr] = None
    city: Optional[StrictStr] = None
    state: Optional[StrictStr] = None
    zipcode: Optional[StrictStr] = None
    einvoicing: Optional[StrictBool] = None
    email: Optional[StrictStr] = None
    legal_name: Optional[StrictStr] = None
    legal_number: Optional[StrictStr] = None
    timezone: Optional[StrictStr] = None
    email_settings: Optional[List[StrictStr]] = None
    document_numbering: Optional[Literal["per_customer", "per_billing_entity"]] = None
    document_number_prefix: Optional[StrictStr] = None
    tax_identification_number: Optional[StrictStr] = None
    finalize_zero_amount_invoice: Optional[StrictBool] = None
    invoice_footer: Optional[StrictStr] = None
    invoice_grace_period: Optional[StrictInt] = None
    document_locale: Optional[StrictStr] = None
    eu_tax_management: Optional[StrictBool] = None
    periodic_invoice_issuing_date_anchor: Optional[Literal["current_period_end", "next_period_start"]] = None
    periodic_invoice_issuing_date_adjustment: Optional[Literal["keep_anchor", "align_with_finalization_date"]] = None
    logo: Optional[StrictStr] = None
    tax_codes: Optional[List[StrictStr]] = None
    invoice_custom_section_codes: Optional[List[StrictStr]] = None


class BillingEntityUpdate(V2Model):
    code: Optional[StrictStr] = None
    name: Optional[StrictStr] = None
    default_currency: Optional[StrictStr] = None
    country: Optional[StrictStr] = None
    address_line1: Optional[StrictStr] = None
    address_line2: Optional[StrictStr] = None
    phone: Optional[StrictStr] = None
    city: Optional[StrictStr] = None
    state: Optional[StrictStr] = None
    zipcode: Optional[StrictStr] = None
    einvoicing: Optional[StrictBool] = None
    email: Optional[StrictStr] = None
    legal_name: Optional[StrictStr] = None
    legal_number: Optional[StrictStr] = None
    timezone: Optional[StrictStr] = None
    email_settings: Optional[List[StrictStr]] = None
    document_numbering: Optional[Literal["per_customer", "per_billing_entity"]] = None
    document_number_prefix: Optional[StrictStr] = None
    tax_identification_number: Optional[StrictStr] = None
    finalize_zero_amount_invoice: Optional[StrictBool] = None
    invoice_footer: Optional[StrictStr] = None
    invoice_grace_period: Optional[StrictInt] = None
    document_locale: Optional[StrictStr] = None
    eu_tax_management: Optional[StrictBool] = None
    periodic_invoice_issuing_date_anchor: Optional[Literal["current_period_end", "next_period_start"]] = None
    periodic_invoice_issuing_date_adjustment: Optional[Literal["keep_anchor", "align_with_finalization_date"]] = None
    logo: Optional[StrictStr] = None
    tax_codes: Optional[List[StrictStr]] = None
    invoice_custom_section_codes: Optional[List[StrictStr]] = None


class BillableMetricCreate(V2Model):
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = None
    field_name: Optional[StrictStr] = None
    expression: Optional[StrictStr] = None
    rounding_precision: Optional[StrictInt] = None
    aggregation_type: Literal[
        "count_agg", "sum_agg", "max_agg", "unique_count_agg", "weighted_sum_agg", "latest_agg"
    ] = Field(...)
    weighted_interval: Optional[Literal["seconds"]] = None
    recurring: Optional[StrictBool] = None
    rounding_function: Optional[Literal["ceil", "floor", "round"]] = None
    filters: Optional[List["BillableMetricCreateFiltersItem"]] = None


class BillableMetricCreateFiltersItem(V2Model):
    key: StrictStr = Field(...)
    values: List[StrictStr] = Field(...)


class BillableMetricUpdate(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    field_name: Optional[StrictStr] = None
    expression: Optional[StrictStr] = None
    rounding_precision: Optional[StrictInt] = None
    aggregation_type: Optional[
        Literal["count_agg", "sum_agg", "max_agg", "unique_count_agg", "weighted_sum_agg", "latest_agg"]
    ] = None
    weighted_interval: Optional[Literal["seconds"]] = None
    recurring: Optional[StrictBool] = None
    rounding_function: Optional[Literal["ceil", "floor", "round"]] = None
    filters: Optional[List["BillableMetricUpdateFiltersItem"]] = None


class BillableMetricUpdateFiltersItem(V2Model):
    key: StrictStr = Field(...)
    values: List[StrictStr] = Field(...)


class EventCreate(V2Model):
    transaction_id: StrictStr = Field(...)
    code: StrictStr = Field(...)
    external_contract_id: Optional[StrictStr] = None
    timestamp: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    precise_total_amount_cents: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    properties: Optional[Dict[str, Any]] = None


class WebhookEndpointCreate(V2Model):
    name: Optional[StrictStr] = None
    webhook_url: StrictStr = Field(...)
    signature_algo: Optional[Literal["standard_webhooks"]] = None
    event_types: Optional[List[Union["WebhookEventTypeEnum", Literal["*"]]]] = None


class WebhookEndpointUpdate(V2Model):
    name: Optional[StrictStr] = None
    webhook_url: Optional[StrictStr] = None
    signature_algo: Optional[Literal["standard_webhooks"]] = None
    event_types: Optional[List[Union["WebhookEventTypeEnum", Literal["*"]]]] = None


class FeatureCreate(V2Model):
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    privileges: Optional[List["FeaturePrivilegeBaseInput"]] = None


class FeatureUpdate(V2Model):
    name: Optional[StrictStr] = None
    description: Optional[StrictStr] = None


class FeaturePrivilegeCreate(V2Model):
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = None
    value_type: Optional[Literal["integer", "string", "boolean", "select"]] = None
    select_options: Optional[List[StrictStr]] = None


class FeaturePrivilegeUpdate(V2Model):
    name: Optional[StrictStr] = None
    select_options: Optional[List[StrictStr]] = None


class PlanWalletCreate(V2Model):
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    currency: StrictStr = Field(...)
    tax_application: Optional[Literal["tax_on_consumption", "tax_on_purchase"]] = None
    priority: Optional[StrictInt] = None
    top_up_min_amount_cents: Optional[StrictInt] = None
    top_up_max_amount_cents: Optional[StrictInt] = None
    tax_codes: Optional[List[StrictStr]] = None
    applies_to: Optional["CatalogWalletAppliesToInput"] = None
    metadata: Optional[Dict[str, Optional[StrictStr]]] = None


class PlanWalletUpdate(V2Model):
    code: Optional[StrictStr] = None
    name: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    currency: Optional[StrictStr] = None
    tax_application: Optional[Literal["tax_on_consumption", "tax_on_purchase"]] = None
    priority: Optional[StrictInt] = None
    top_up_min_amount_cents: Optional[StrictInt] = None
    top_up_max_amount_cents: Optional[StrictInt] = None
    tax_codes: Optional[List[StrictStr]] = None
    applies_to: Optional["CatalogWalletAppliesToInput"] = None
    metadata: Optional[Dict[str, Optional[StrictStr]]] = None


class ContractWalletCreate(V2Model):
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    currency: StrictStr = Field(...)
    tax_application: Optional[Literal["tax_on_consumption", "tax_on_purchase"]] = None
    priority: Optional[StrictInt] = None
    top_up_min_amount_cents: Optional[StrictInt] = None
    top_up_max_amount_cents: Optional[StrictInt] = None
    tax_codes: Optional[List[StrictStr]] = None
    applies_to: Optional["CatalogWalletAppliesToInput"] = None
    metadata: Optional[Dict[str, Optional[StrictStr]]] = None


class ContractWalletUpdate(V2Model):
    code: Optional[StrictStr] = None
    name: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    currency: Optional[StrictStr] = None
    tax_application: Optional[Literal["tax_on_consumption", "tax_on_purchase"]] = None
    priority: Optional[StrictInt] = None
    top_up_min_amount_cents: Optional[StrictInt] = None
    top_up_max_amount_cents: Optional[StrictInt] = None
    tax_codes: Optional[List[StrictStr]] = None
    applies_to: Optional["CatalogWalletAppliesToInput"] = None
    metadata: Optional[Dict[str, Optional[StrictStr]]] = None


class CatalogWalletAlertCreate(V2Model):
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = None
    alert_type: Literal["balance", "ongoing_balance"] = Field(...)
    thresholds: List["CatalogWalletAlertThresholdInput"] = Field(...)


class CatalogWalletAlertUpdate(V2Model):
    name: Optional[StrictStr] = None
    thresholds: Optional[List["CatalogWalletAlertThresholdInput"]] = None


class ContractAlertCreate(V2Model):
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = None
    alert_type: Literal["usage_amount", "usage_units"] = Field(...)
    scope: List["ContractAlertScopeInput"] = Field(...)
    window: Optional["ContractAlertWindowInput"] = None
    thresholds: List["AlertThresholdInput"] = Field(...)


class ContractAlertUpdate(V2Model):
    name: Optional[StrictStr] = None
    thresholds: Optional[List["AlertThresholdInput"]] = None


class TaxObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    rate: Union[StrictInt, StrictFloat] = Field(...)
    description: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class CursorPaginationMeta(V2ResponseModel):
    next_cursor: Optional[StrictStr] = Field(...)
    prev_cursor: Optional[StrictStr] = Field(...)
    total_count: Optional[StrictInt] = None
    total_count_estimated: Optional[Literal[True]] = None


class TaxesPaginated(V2ResponseModel):
    taxes: List["TaxObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ApiError(V2ResponseModel):
    code: StrictStr = Field(...)
    details: List["ApiErrorDetailsItem"] = Field(...)


class ApiErrorDetailsItem(V2ResponseModel):
    code: StrictStr = Field(...)
    field: StrictStr = Field(...)
    meta: "ApiErrorDetailsItemMeta" = Field(...)


class ApiErrorDetailsItemMeta(V2ResponseModel):
    min: Optional[StrictInt] = None
    max: Optional[StrictInt] = None
    min_length: Optional[StrictInt] = None
    max_length: Optional[StrictInt] = None
    max_items: Optional[StrictInt] = None
    allowed_values: Optional[List[StrictStr]] = None
    invalid_values: Optional[List[StrictStr]] = None
    value: Optional[StrictStr] = None
    resource: Optional[StrictStr] = None
    provider_name: Optional[StrictStr] = None
    provider_code: Optional[StrictStr] = None
    provider_error_code: Optional[StrictStr] = None


class TaxBaseInput(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    rate: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    description: Optional[StrictStr] = None


class TaxCreateInput(V2Model):
    tax: "TaxCreate" = Field(...)


class Tax(V2ResponseModel):
    tax: "TaxObject" = Field(...)


class TaxUpdateInput(V2Model):
    tax: "TaxUpdate" = Field(...)


class ProductCategoryObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = Field(...)
    invoice_display_name: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class ProductCategoriesPaginated(V2ResponseModel):
    product_categories: List["ProductCategoryObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ProductCategoryBaseInput(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None


class ProductCategoryCreateInput(V2Model):
    product_category: "ProductCategoryCreate" = Field(...)


class ProductCategory(V2ResponseModel):
    product_category: "ProductCategoryObject" = Field(...)


class ProductCategoryUpdateInput(V2Model):
    product_category: "ProductCategoryUpdate" = Field(...)


class BillableMetricObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = Field(...)
    aggregation_type: StrictStr = Field(...)
    weighted_interval: Optional[StrictStr] = Field(...)
    recurring: StrictBool = Field(...)
    rounding_function: Optional[StrictStr] = Field(...)
    rounding_precision: Optional[StrictInt] = Field(...)
    field_name: Optional[StrictStr] = Field(...)
    expression: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class ProductObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = Field(...)
    invoice_display_name: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    product_category_code: Optional[StrictStr] = Field(...)
    billable_metric_code: Optional[StrictStr] = Field(...)
    product_type: StrictStr = Field(...)
    product_category: Optional["ProductCategoryObject"] = None
    billable_metric: Optional["BillableMetricObject"] = None


class ProductsPaginated(V2ResponseModel):
    products: List["ProductObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ProductBaseInput(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    product_type: Optional[Literal["metered", "fixed"]] = None
    product_category_code: Optional[StrictStr] = None
    billable_metric_code: Optional[StrictStr] = None


class ProductCreateInput(V2Model):
    product: "ProductCreate" = Field(...)


class Product(V2ResponseModel):
    product: "ProductObject" = Field(...)


class ProductUpdateInput(V2Model):
    product: "ProductUpdate" = Field(...)


class ProductFilterValueObject(V2ResponseModel):
    key: StrictStr = Field(...)
    value: Optional[StrictStr] = Field(...)


class ProductFilterObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = Field(...)
    invoice_display_name: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    product_code: StrictStr = Field(...)
    product_category_code: Optional[StrictStr] = Field(...)
    values: List["ProductFilterValueObject"] = Field(...)


class ProductFiltersPaginated(V2ResponseModel):
    filters: List["ProductFilterObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ProductFilterValueInput(V2Model):
    key: StrictStr = Field(...)
    value: Optional[StrictStr] = None


class ProductFilterBaseInput(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    values: Optional[List["ProductFilterValueInput"]] = None


class ProductFilterCreateInput(V2Model):
    filter: "ProductFilterCreate" = Field(...)


class ProductFilter(V2ResponseModel):
    filter: "ProductFilterObject" = Field(...)


class ProductFilterUpdateInput(V2Model):
    filter: "ProductFilterUpdate" = Field(...)


class RateTierObject(V2ResponseModel):
    to_value: Optional[StrictStr] = Field(...)
    flat_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    per_unit_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    rate: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None


class RatePropertiesObject(V2ResponseModel):
    amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    free_units: Optional[StrictInt] = None
    package_size: Optional[StrictInt] = None
    rate: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    fixed_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    free_units_per_events: Optional[StrictInt] = None
    free_units_per_total_aggregation: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    per_transaction_min_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    per_transaction_max_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    graduated_ranges: Optional[List["RateTierObject"]] = None
    volume_ranges: Optional[List["RateTierObject"]] = None
    graduated_percentage_ranges: Optional[List["RateTierObject"]] = None

    @root_validator(pre=True)
    def reject_pricing_group_keys(cls, values):
        if "pricing_group_keys" in values:
            raise ValueError("pricing_group_keys is not supported in rate_properties")
        return values


class RateCardRateObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    code: StrictStr = Field(...)
    rate_card_code: Optional[StrictStr] = Field(...)
    status: StrictStr = Field(...)
    rate_model: StrictStr = Field(...)
    rate_properties: "RatePropertiesObject" = Field(...)
    min_amount_cents: StrictInt = Field(...)
    billing_interval_count: StrictInt = Field(...)
    billing_interval_unit: StrictStr = Field(...)
    applied_pricing_unit_conversion_rate: Optional[StrictStr] = Field(...)
    effective_from: StrictStr = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class RateCardObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    product_code: StrictStr = Field(...)
    product_filter_code: Optional[StrictStr] = Field(...)
    currency: StrictStr = Field(...)
    billing_timing: StrictStr = Field(...)
    proration: StrictBool = Field(...)
    display_on_invoice: StrictBool = Field(...)
    regroup_paid_fees: Optional[StrictStr] = Field(...)
    applied_pricing_unit_code: Optional[StrictStr] = Field(...)
    active_rate: Optional["RateCardRateObject"] = None
    rates: Optional[List["RateCardRateObject"]] = None
    taxes: Optional[List["TaxObject"]] = None
    product: Optional["ProductObject"] = None
    product_filter: Optional["ProductFilterObject"] = None


class RateCardsPaginated(V2ResponseModel):
    rate_cards: List["RateCardObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class RateTierInput(V2Model):
    to_value: Optional[Union[StrictStr, Union[StrictInt, StrictFloat]]] = None
    flat_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    per_unit_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    rate: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None


class RatePropertiesInput(V2Model):
    amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    free_units: Optional[StrictInt] = None
    package_size: Optional[StrictInt] = None
    rate: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    fixed_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    free_units_per_events: Optional[StrictInt] = None
    free_units_per_total_aggregation: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    per_transaction_min_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    per_transaction_max_amount: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    graduated_ranges: Optional[List["RateTierInput"]] = None
    volume_ranges: Optional[List["RateTierInput"]] = None
    graduated_percentage_ranges: Optional[List["RateTierInput"]] = None

    @root_validator(pre=True)
    def reject_pricing_group_keys(cls, values):
        if "pricing_group_keys" in values:
            raise ValueError("pricing_group_keys is not supported in rate_properties")
        return values


class RateCardRateBaseInput(V2Model):
    code: Optional[StrictStr] = None
    effective_from: Optional[StrictStr] = None
    rate_model: Optional[
        Literal["standard", "graduated", "package", "percentage", "volume", "graduated_percentage", "custom", "dynamic"]
    ] = None
    rate_properties: Optional["RatePropertiesInput"] = None
    min_amount_cents: Optional[StrictInt] = None
    billing_interval_count: Optional[StrictInt] = None
    billing_interval_unit: Optional[Literal["day", "week", "month", "year"]] = None
    applied_pricing_unit_conversion_rate: Optional[StrictStr] = None


class RateCardBaseInput(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    currency: Optional[StrictStr] = None
    billing_timing: Optional[Literal["arrears", "advance"]] = None
    proration: Optional[StrictBool] = None
    display_on_invoice: Optional[StrictBool] = None
    regroup_paid_fees: Optional[Literal["invoice"]] = None
    applied_pricing_unit_code: Optional[StrictStr] = None
    tax_codes: Optional[List[StrictStr]] = None
    product_code: Optional[StrictStr] = None
    product_filter_code: Optional[StrictStr] = None
    rates: Optional[List["RateCardBaseInputRatesItem"]] = None


class RateCardBaseInputRatesItem(V2Model):
    code: StrictStr = Field(...)
    effective_from: StrictStr = Field(...)
    rate_model: Literal[
        "standard", "graduated", "package", "percentage", "volume", "graduated_percentage", "custom", "dynamic"
    ] = Field(...)
    rate_properties: Optional["RatePropertiesInput"] = None
    min_amount_cents: Optional[StrictInt] = None
    billing_interval_count: Optional[StrictInt] = None
    billing_interval_unit: Literal["day", "week", "month", "year"] = Field(...)
    applied_pricing_unit_conversion_rate: Optional[StrictStr] = None


class RateCardCreateInput(V2Model):
    rate_card: "RateCardCreate" = Field(...)


class RateCard(V2ResponseModel):
    rate_card: "RateCardObject" = Field(...)


class RateCardUpdateInput(V2Model):
    rate_card: "RateCardUpdate" = Field(...)


class RateCardRatesCollection(V2ResponseModel):
    rates: List["RateCardRateObject"] = Field(...)


class RateCardRateCreateInput(V2Model):
    rate: "RateCardRateCreate" = Field(...)


class RateCardRate(V2ResponseModel):
    rate: "RateCardRateObject" = Field(...)


class RateCardRateUpdateInput(V2Model):
    rate: "RateCardRateUpdate" = Field(...)


class CatalogPlanObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = Field(...)
    invoice_display_name: Optional[StrictStr] = Field(...)
    currency: StrictStr = Field(...)
    created_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    taxes: Optional[List["TaxObject"]] = None


class CatalogPlansPaginated(V2ResponseModel):
    plans: List["CatalogPlanObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class CatalogPlanBaseInput(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    invoice_display_name: Optional[StrictStr] = None
    currency: Optional[StrictStr] = None
    tax_codes: Optional[List[StrictStr]] = None


class CatalogPlanCreateInput(V2Model):
    plan: "CatalogPlanCreate" = Field(...)


class CatalogPlan(V2ResponseModel):
    plan: "CatalogPlanObject" = Field(...)


class CatalogPlanUpdateInput(V2Model):
    plan: "CatalogPlanUpdate" = Field(...)


class PlanAppliedRateCardObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    plan_code: StrictStr = Field(...)
    rate_card_code: StrictStr = Field(...)
    product_code: StrictStr = Field(...)
    product_filter_code: Optional[StrictStr] = Field(...)
    units: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class PlanAppliedRateCardsPaginated(V2ResponseModel):
    applied_rate_cards: List["PlanAppliedRateCardObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class RateOverrideInput(V2Model):
    rate_model: Literal[
        "standard", "graduated", "package", "percentage", "volume", "graduated_percentage", "custom", "dynamic"
    ] = Field(...)
    rate_properties: Optional["RatePropertiesInput"] = None
    min_amount_cents: Optional[StrictInt] = None
    billing_interval_count: Optional[StrictInt] = None
    billing_interval_unit: Optional[Literal["day", "week", "month", "year"]] = None
    pricing_unit_conversion_rate: Optional[StrictStr] = None


class RatePhaseBaseInput(V2Model):
    code: Optional[StrictStr] = None
    position: Optional[StrictInt] = None
    name: Optional[StrictStr] = None
    billing_interval_cycle_count: Optional[StrictInt] = None
    rate_override: Optional["RateOverrideInput"] = None


class PlanAppliedRateCardBaseInput(V2Model):
    rate_card_code: Optional[StrictStr] = None
    units: Optional[StrictStr] = None
    rate_phases: Optional[List["PlanAppliedRateCardBaseInputRatePhasesItem"]] = None


class PlanAppliedRateCardBaseInputRatePhasesItem(V2Model):
    code: StrictStr = Field(...)
    position: StrictInt = Field(...)
    name: Optional[StrictStr] = None
    billing_interval_cycle_count: Optional[StrictInt] = None
    rate_override: Optional["RateOverrideInput"] = None


class PlanAppliedRateCardCreateInput(V2Model):
    applied_rate_card: "PlanAppliedRateCardCreate" = Field(...)


class PlanAppliedRateCard(V2ResponseModel):
    applied_rate_card: "PlanAppliedRateCardObject" = Field(...)


class PlanAppliedRateCardUpdateInput(V2Model):
    applied_rate_card: "PlanAppliedRateCardUpdate" = Field(...)


class RateOverrideObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    rate_model: StrictStr = Field(...)
    rate_properties: "RatePropertiesObject" = Field(...)
    min_amount_cents: StrictInt = Field(...)
    billing_interval_count: Optional[StrictInt] = Field(...)
    billing_interval_unit: Optional[StrictStr] = Field(...)
    pricing_unit_conversion_rate: Optional[StrictStr] = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class RatePhaseObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    code: StrictStr = Field(...)
    position: StrictInt = Field(...)
    name: Optional[StrictStr] = Field(...)
    billing_interval_cycle_count: Optional[StrictInt] = Field(...)
    rate_override: Optional["RateOverrideObject"] = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class PlanRatePhasesCollection(V2ResponseModel):
    rate_phases: List["RatePhaseObject"] = Field(...)


class RatePhaseCreateInput(V2Model):
    rate_phase: "RatePhaseCreate" = Field(...)


class PlanRatePhase(V2ResponseModel):
    rate_phase: "RatePhaseObject" = Field(...)


class RatePhaseUpdateInput(V2Model):
    rate_phase: "RatePhaseUpdate" = Field(...)


class ContractAppliedRateCardObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    external_contract_id: StrictStr = Field(...)
    rate_card_code: StrictStr = Field(...)
    product_code: StrictStr = Field(...)
    product_filter_code: Optional[StrictStr] = Field(...)
    units: Optional[StrictStr] = Field(...)
    effective_date: StrictStr = Field(...)
    billing_anchor_date: StrictStr = Field(...)
    next_billing_at: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    billing_scope: StrictStr = Field(...)


class ContractAppliedRateCardsPaginated(V2ResponseModel):
    applied_rate_cards: List["ContractAppliedRateCardObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ContractAppliedRateCardBaseInput(V2Model):
    rate_card_code: Optional[StrictStr] = None
    units: Optional[StrictStr] = None
    rate_phases: Optional[List["ContractAppliedRateCardBaseInputRatePhasesItem"]] = None
    billing_anchor_date: Optional[StrictStr] = None
    billing_scope: Optional[Literal["cycle", "segment"]] = None


class ContractAppliedRateCardBaseInputRatePhasesItem(V2Model):
    code: StrictStr = Field(...)
    position: StrictInt = Field(...)
    name: Optional[StrictStr] = None
    billing_interval_cycle_count: Optional[StrictInt] = None
    rate_override: Optional["RateOverrideInput"] = None


class ContractAppliedRateCardCreateInput(V2Model):
    applied_rate_card: "ContractAppliedRateCardCreate" = Field(...)


class ContractAppliedRateCard(V2ResponseModel):
    applied_rate_card: "ContractAppliedRateCardObject" = Field(...)


class ContractAppliedRateCardUpdateInput(V2Model):
    applied_rate_card: "ContractAppliedRateCardUpdate" = Field(...)


class ContractRatePhasesCollection(V2ResponseModel):
    rate_phases: List["RatePhaseObject"] = Field(...)


class ContractRatePhase(V2ResponseModel):
    rate_phase: "RatePhaseObject" = Field(...)


class CustomerObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    billing_entity_code: StrictStr = Field(...)
    external_id: StrictStr = Field(...)
    account_type: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    firstname: Optional[StrictStr] = Field(...)
    lastname: Optional[StrictStr] = Field(...)
    customer_type: Optional[StrictStr] = Field(...)
    sequential_id: Optional[StrictInt] = Field(...)
    slug: Optional[StrictStr] = Field(...)
    country: Optional[StrictStr] = Field(...)
    address_line1: Optional[StrictStr] = Field(...)
    address_line2: Optional[StrictStr] = Field(...)
    state: Optional[StrictStr] = Field(...)
    zipcode: Optional[StrictStr] = Field(...)
    email: Optional[StrictStr] = Field(...)
    city: Optional[StrictStr] = Field(...)
    url: Optional[StrictStr] = Field(...)
    phone: Optional[StrictStr] = Field(...)
    logo_url: Optional[StrictStr] = Field(...)
    legal_name: Optional[StrictStr] = Field(...)
    legal_number: Optional[StrictStr] = Field(...)
    currency: Optional[StrictStr] = Field(...)
    tax_identification_number: Optional[StrictStr] = Field(...)
    timezone: Optional[StrictStr] = Field(...)
    applicable_timezone: StrictStr = Field(...)
    external_salesforce_id: Optional[StrictStr] = Field(...)
    finalize_zero_amount_invoice: StrictStr = Field(...)
    skip_invoice_custom_sections: StrictBool = Field(...)
    invoice_grace_period: Optional[StrictInt] = Field(...)
    periodic_invoice_issuing_date_anchor: Optional[StrictStr] = Field(...)
    periodic_invoice_issuing_date_adjustment: Optional[StrictStr] = Field(...)
    payment_provider: Optional[StrictStr] = Field(...)
    payment_provider_code: Optional[StrictStr] = Field(...)
    provider_customer_id: Optional[StrictStr] = Field(...)
    provider_payment_methods: Optional[List[StrictStr]] = Field(...)
    document_locale: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    x402_agent_address: Optional[StrictStr] = None


class InvoiceCustomSectionObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    code: StrictStr = Field(...)
    name: StrictStr = Field(...)
    description: Optional[StrictStr] = Field(...)
    details: Optional[StrictStr] = Field(...)
    display_name: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class ContractObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    external_id: StrictStr = Field(...)
    code: Optional[StrictStr] = Field(...)
    lago_customer_id: StrictStr = Field(...)
    external_customer_id: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    plan_code: Optional[StrictStr] = Field(...)
    status: StrictStr = Field(...)
    consolidate_invoice: StrictBool = Field(...)
    purchase_order_number: Optional[StrictStr] = Field(...)
    billing_anchor_date: Optional[StrictStr] = Field(...)
    effective_billing_anchor_date: Optional[StrictStr] = Field(...)
    skip_invoice_custom_sections: StrictBool = Field(...)
    started_at: Optional[StrictStr] = Field(...)
    ended_at: Optional[StrictStr] = Field(...)
    terminated_at: Optional[StrictStr] = Field(...)
    canceled_at: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    applied_rate_cards: Optional[List["ContractAppliedRateCardObject"]] = None
    plan: Optional["CatalogPlanObject"] = None
    customer: Optional["CustomerObject"] = None
    invoice_custom_sections: Optional[List["InvoiceCustomSectionObject"]] = None


class ContractsPaginated(V2ResponseModel):
    contracts: List["ContractObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ContractBaseInput(V2Model):
    external_id: Optional[StrictStr] = None
    code: Optional[StrictStr] = Field(None, min_length=1)
    external_customer_id: Optional[StrictStr] = None
    name: Optional[StrictStr] = None
    plan_code: Optional[StrictStr] = None
    status: Optional[Literal["draft"]] = None
    billing_anchor_date: Optional[StrictStr] = None
    started_at: Optional[StrictStr] = None
    ended_at: Optional[StrictStr] = None
    consolidate_invoice: Optional[StrictBool] = None
    purchase_order_number: Optional[StrictStr] = None
    invoice_custom_section: Optional["ContractBaseInputInvoiceCustomSection"] = None


class ContractBaseInputInvoiceCustomSection(V2Model):
    skip_invoice_custom_sections: Optional[StrictBool] = None
    invoice_custom_section_codes: Optional[List[StrictStr]] = None


class ContractCreateInput(V2Model):
    contract: "ContractCreate" = Field(...)


class Contract(V2ResponseModel):
    contract: "ContractObject" = Field(...)


class ContractUpdateInput(V2Model):
    contract: "ContractUpdate" = Field(...)


class RateCardUsageSegmentObject(V2ResponseModel):
    rate_model: StrictStr = Field(...)
    rate_properties: Dict[str, Any] = Field(...)
    units: StrictStr = Field(...)
    events_count: StrictInt = Field(...)
    amount_cents: StrictInt = Field(...)
    from_datetime: StrictStr = Field(...)
    to_datetime: StrictStr = Field(...)


class RateCardUsageObject(V2ResponseModel):
    rate_card_code: StrictStr = Field(...)
    rate_card_name: StrictStr = Field(...)
    product_code: StrictStr = Field(...)
    product_name: StrictStr = Field(...)
    product_category_code: Optional[StrictStr] = Field(...)
    product_category_name: Optional[StrictStr] = Field(...)
    product_filter_code: Optional[StrictStr] = Field(...)
    product_filter_name: Optional[StrictStr] = Field(...)
    invoice_display_name: StrictStr = Field(...)
    product_type: StrictStr = Field(...)
    billable_metric_code: Optional[StrictStr] = Field(...)
    billing_timing: StrictStr = Field(...)
    rate_phase_code: Optional[StrictStr] = Field(...)
    rate_phase_name: Optional[StrictStr] = Field(...)
    rate_source: StrictStr = Field(...)
    units: StrictStr = Field(...)
    events_count: StrictInt = Field(...)
    amount_cents: StrictInt = Field(...)
    from_datetime: StrictStr = Field(...)
    to_datetime: StrictStr = Field(...)
    segments: List["RateCardUsageSegmentObject"] = Field(...)


class ContractUsageObject(V2ResponseModel):
    external_contract_id: StrictStr = Field(...)
    external_customer_id: StrictStr = Field(...)
    currency: StrictStr = Field(...)
    amount_cents: StrictInt = Field(...)
    taxes_amount_cents: StrictInt = Field(...)
    total_amount_cents: StrictInt = Field(...)
    rate_cards: List["RateCardUsageObject"] = Field(...)


class ContractUsage(V2ResponseModel):
    current_usage: "ContractUsageObject" = Field(...)


class FeePricingUnitDetailsObject(V2ResponseModel):
    lago_pricing_unit_id: StrictStr = Field(...)
    pricing_unit_code: StrictStr = Field(...)
    short_name: StrictStr = Field(...)
    amount_cents: StrictInt = Field(...)
    precise_amount_cents: StrictStr = Field(...)
    unit_amount_cents: StrictInt = Field(...)
    precise_unit_amount: StrictStr = Field(...)
    conversion_rate: StrictStr = Field(...)


class FeeAppliedTaxObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_fee_id: StrictStr = Field(...)
    lago_tax_id: Optional[StrictStr] = Field(...)
    tax_name: StrictStr = Field(...)
    tax_code: StrictStr = Field(...)
    tax_rate: Union[StrictInt, StrictFloat] = Field(...)
    tax_description: Optional[StrictStr] = Field(...)
    amount_cents: StrictInt = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)


class InvoiceObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    number: StrictStr = Field(...)
    invoice_type: StrictStr = Field(...)
    status: StrictStr = Field(...)
    payment_status: StrictStr = Field(...)
    billing_entity_code: StrictStr = Field(...)
    lago_customer_id: Optional[StrictStr] = Field(...)
    external_customer_id: StrictStr = Field(...)
    currency: Optional[StrictStr] = Field(...)
    issuing_date: Optional[StrictStr] = Field(...)
    payment_due_date: Optional[StrictStr] = Field(...)
    payment_overdue: Optional[StrictBool] = Field(...)
    purchase_order_number: Optional[StrictStr] = Field(...)
    fees_amount_cents: StrictInt = Field(...)
    sub_total_excluding_taxes_amount_cents: StrictInt = Field(...)
    taxes_amount_cents: StrictInt = Field(...)
    sub_total_including_taxes_amount_cents: StrictInt = Field(...)
    credit_notes_amount_cents: StrictInt = Field(...)
    total_amount_cents: StrictInt = Field(...)
    total_offsetted_credit_note_amount_cents: StrictInt = Field(...)
    total_paid_amount_cents: StrictInt = Field(...)
    total_due_amount_cents: StrictInt = Field(...)
    pdf_url: Optional[StrictStr] = Field(...)
    xml_url: Optional[StrictStr] = Field(...)
    payment_dispute_lost_at: Optional[StrictStr] = Field(...)
    voided_at: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    fees: Optional[List["FeeObject"]] = None
    applied_taxes: Optional[List["InvoiceAppliedTaxObject"]] = None
    customer: Optional["CustomerObject"] = None
    contracts: Optional[List["ContractObject"]] = None
    applied_invoice_custom_sections: Optional[List["AppliedInvoiceCustomSectionObject"]] = None
    error_details: Optional[List["ErrorDetailObject"]] = None


class FeeObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_invoice_id: Optional[StrictStr] = Field(...)
    fee_type: StrictStr = Field(...)
    lago_customer_id: Optional[StrictStr] = Field(...)
    external_customer_id: Optional[StrictStr] = Field(...)
    lago_contract_id: Optional[StrictStr] = Field(...)
    external_contract_id: Optional[StrictStr] = Field(...)
    lago_product_id: Optional[StrictStr] = Field(...)
    product_code: Optional[StrictStr] = Field(...)
    lago_product_category_id: Optional[StrictStr] = Field(...)
    product_category_code: Optional[StrictStr] = Field(...)
    lago_product_filter_id: Optional[StrictStr] = Field(...)
    product_filter_code: Optional[StrictStr] = Field(...)
    lago_rate_card_id: Optional[StrictStr] = Field(...)
    rate_card_code: Optional[StrictStr] = Field(...)
    lago_rate_id: Optional[StrictStr] = Field(...)
    rate_code: Optional[StrictStr] = Field(...)
    lago_rate_override_id: Optional[StrictStr] = Field(...)
    lago_true_up_parent_fee_id: Optional[StrictStr] = Field(...)
    lago_true_up_fee_id: Optional[StrictStr] = Field(...)
    event_transaction_id: Optional[StrictStr] = Field(...)
    display_on_invoice: Optional[StrictBool] = Field(...)
    product_invoice_display_name: Optional[StrictStr] = Field(...)
    product_category_invoice_display_name: Optional[StrictStr] = Field(...)
    product_filter_invoice_display_name: Optional[StrictStr] = Field(...)
    filters: Optional[Dict[str, List[Optional[StrictStr]]]] = Field(...)
    billing_timing: StrictStr = Field(...)
    grouped_by: Dict[str, Any] = Field(...)
    currency: StrictStr = Field(...)
    units: StrictStr = Field(...)
    total_aggregated_units: Optional[StrictStr] = Field(...)
    events_count: Optional[StrictInt] = Field(...)
    unit_amount_cents: StrictInt = Field(...)
    precise_unit_amount_cents: StrictStr = Field(...)
    amount_cents: StrictInt = Field(...)
    sub_total_excluding_taxes_amount_cents: StrictInt = Field(...)
    taxes_amount_cents: StrictInt = Field(...)
    total_amount_cents: StrictInt = Field(...)
    amount_details: Dict[str, Any] = Field(...)
    pricing_unit_details: Optional["FeePricingUnitDetailsObject"] = Field(...)
    payment_status: StrictStr = Field(...)
    from_datetime: Optional[StrictStr] = Field(...)
    to_datetime: Optional[StrictStr] = Field(...)
    succeeded_at: Optional[StrictStr] = Field(...)
    failed_at: Optional[StrictStr] = Field(...)
    refunded_at: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    applied_taxes: Optional[List["FeeAppliedTaxObject"]] = None
    invoice: Optional["InvoiceObject"] = None
    product: Optional["ProductObject"] = None
    product_filter: Optional["ProductFilterObject"] = None
    rate_card: Optional["RateCardObject"] = None
    rate: Optional["RateCardRateObject"] = None
    contract: Optional["ContractObject"] = None
    customer: Optional["CustomerObject"] = None
    lago_wallet_id: Optional[StrictStr] = Field(...)
    wallet_code: Optional[StrictStr] = Field(...)
    lago_wallet_transaction_id: Optional[StrictStr] = Field(...)


class InvoiceAppliedTaxObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_invoice_id: StrictStr = Field(...)
    lago_tax_id: Optional[StrictStr] = Field(...)
    tax_name: StrictStr = Field(...)
    tax_code: StrictStr = Field(...)
    tax_rate: Union[StrictInt, StrictFloat] = Field(...)
    tax_description: Optional[StrictStr] = Field(...)
    amount_cents: StrictInt = Field(...)
    fees_amount_cents: StrictInt = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)


class AppliedInvoiceCustomSectionObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_invoice_id: StrictStr = Field(...)
    code: StrictStr = Field(...)
    details: Optional[StrictStr] = Field(...)
    display_name: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)


class ErrorDetailObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    error_code: StrictStr = Field(...)
    details: Dict[str, Any] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class InvoicesPaginated(V2ResponseModel):
    invoices: List["InvoiceObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class Invoice(V2ResponseModel):
    invoice: "InvoiceObject" = Field(...)


class InvoiceBaseInput(V2Model):
    payment_status: Optional[Literal["pending", "succeeded", "failed"]] = None


class InvoiceUpdateInput(V2Model):
    invoice: "InvoiceUpdate" = Field(...)


class FeesPaginated(V2ResponseModel):
    fees: List["FeeObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class Fee(V2ResponseModel):
    fee: "FeeObject" = Field(...)


class FeeBaseInput(V2Model):
    payment_status: Optional[Literal["pending", "succeeded", "failed", "refunded"]] = None


class FeeUpdateInput(V2Model):
    fee: "FeeUpdate" = Field(...)


class VoidInvoiceInput(V2Model):
    generate_credit_note: Optional[StrictBool] = None
    refund_amount: Optional[StrictInt] = None
    credit_amount: Optional[StrictInt] = None


class ResendEmailInput(V2Model):
    to: Optional[List[StrictStr]] = None
    cc: Optional[List[StrictStr]] = None
    bcc: Optional[List[StrictStr]] = None


class PaymentMethodSelectionInput(V2Model):
    payment_method_type: Optional[Literal["provider", "manual"]] = None
    payment_method_id: Optional[StrictStr] = None


class RetryInvoicePaymentInput(V2Model):
    payment_method: Optional["PaymentMethodSelectionInput"] = None


class InvoicePaymentUrlObject(V2ResponseModel):
    lago_customer_id: Optional[StrictStr] = Field(...)
    external_customer_id: StrictStr = Field(...)
    payment_provider: Optional[StrictStr] = Field(...)
    lago_invoice_id: StrictStr = Field(...)
    payment_url: StrictStr = Field(...)


class InvoicePaymentUrl(V2ResponseModel):
    payment_url: "InvoicePaymentUrlObject" = Field(...)


class PaymentObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_customer_id: StrictStr = Field(...)
    external_customer_id: StrictStr = Field(...)
    lago_payable_id: Optional[StrictStr] = Field(...)
    payable_type: StrictStr = Field(...)
    lago_invoice_ids: List[StrictStr] = Field(...)
    amount_cents: StrictInt = Field(...)
    currency: StrictStr = Field(...)
    status: StrictStr = Field(...)
    payment_status: Optional[StrictStr] = Field(...)
    payment_type: StrictStr = Field(...)
    reference: Optional[StrictStr] = Field(...)
    payment_provider_code: Optional[StrictStr] = Field(...)
    payment_provider_type: Optional[StrictStr] = Field(...)
    provider_payment_id: Optional[StrictStr] = Field(...)
    provider_customer_id: Optional[StrictStr] = Field(...)
    next_action: Optional[Dict[str, Any]] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)


class PaymentsPaginated(V2ResponseModel):
    payments: List["PaymentObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class PaymentBaseInput(V2Model):
    invoice_id: Optional[StrictStr] = None
    amount_cents: Optional[StrictInt] = None
    reference: Optional[StrictStr] = None
    paid_at: Optional[StrictStr] = None


class PaymentCreateInput(V2Model):
    payment: "PaymentCreate" = Field(...)


class Payment(V2ResponseModel):
    payment: "PaymentObject" = Field(...)


class PaymentRequestObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_customer_id: StrictStr = Field(...)
    external_customer_id: StrictStr = Field(...)
    email: Optional[StrictStr] = Field(...)
    amount_cents: StrictInt = Field(...)
    currency: StrictStr = Field(...)
    payment_status: StrictStr = Field(...)
    lago_invoice_ids: List[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)


class PaymentRequestsPaginated(V2ResponseModel):
    payment_requests: List["PaymentRequestObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class PaymentRequestBaseInput(V2Model):
    external_customer_id: Optional[StrictStr] = None
    lago_invoice_ids: Optional[List[StrictStr]] = None
    email: Optional[StrictStr] = None
    payment_method: Optional["PaymentMethodSelectionInput"] = None


class PaymentRequestCreateInput(V2Model):
    payment_request: "PaymentRequestCreate" = Field(...)


class PaymentRequest(V2ResponseModel):
    payment_request: "PaymentRequestObject" = Field(...)


class PaymentReceiptObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    number: StrictStr = Field(...)
    lago_payment_id: StrictStr = Field(...)
    pdf_url: Optional[StrictStr] = Field(...)
    xml_url: Optional[StrictStr] = Field(...)
    pdf_url_expires_at: Optional[StrictStr] = Field(...)
    xml_url_expires_at: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    payment: Optional["PaymentObject"] = None


class PaymentReceiptsPaginated(V2ResponseModel):
    payment_receipts: List["PaymentReceiptObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class PaymentReceipt(V2ResponseModel):
    payment_receipt: "PaymentReceiptObject" = Field(...)


class CreditNoteItemObject(V2ResponseModel):
    lago_fee_id: StrictStr = Field(...)
    amount_cents: StrictInt = Field(...)


class CreditNoteAppliedTaxObject(V2ResponseModel):
    lago_tax_id: Optional[StrictStr] = Field(...)
    tax_name: StrictStr = Field(...)
    tax_code: StrictStr = Field(...)
    tax_rate: Union[StrictInt, StrictFloat] = Field(...)
    tax_description: Optional[StrictStr] = Field(...)
    base_amount_cents: StrictInt = Field(...)
    amount_cents: StrictInt = Field(...)


class CreditNoteErrorDetailObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    error_code: StrictStr = Field(...)
    details: Dict[str, Any] = Field(...)


class CreditNoteObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    billing_entity_code: StrictStr = Field(...)
    sequential_id: StrictInt = Field(...)
    number: StrictStr = Field(...)
    lago_invoice_id: StrictStr = Field(...)
    invoice_number: StrictStr = Field(...)
    purchase_order_number: Optional[StrictStr] = Field(...)
    issuing_date: StrictStr = Field(...)
    credit_status: Optional[StrictStr] = Field(...)
    refund_status: Optional[StrictStr] = Field(...)
    reason: StrictStr = Field(...)
    description: Optional[StrictStr] = Field(...)
    currency: StrictStr = Field(...)
    sub_total_excluding_taxes_amount_cents: StrictInt = Field(...)
    taxes_amount_cents: StrictInt = Field(...)
    sub_total_including_taxes_amount_cents: StrictInt = Field(...)
    total_amount_cents: StrictInt = Field(...)
    balance_amount_cents: StrictInt = Field(...)
    credit_amount_cents: StrictInt = Field(...)
    refund_amount_cents: StrictInt = Field(...)
    offset_amount_cents: StrictInt = Field(...)
    file_url: Optional[StrictStr] = Field(...)
    xml_url: Optional[StrictStr] = Field(...)
    self_billed: StrictBool = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    items: Optional[List["CreditNoteItemObject"]] = None
    applied_taxes: Optional[List["CreditNoteAppliedTaxObject"]] = None
    customer: Optional["CustomerObject"] = None
    error_details: Optional[List["CreditNoteErrorDetailObject"]] = None
    metadata: Optional[Dict[str, Any]] = None


class CreditNotesPaginated(V2ResponseModel):
    credit_notes: List["CreditNoteObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class CreditNoteItemInput(V2Model):
    fee_id: StrictStr = Field(...)
    amount_cents: Union[Union[StrictInt, StrictFloat], StrictStr] = Field(...)


class CreditNoteBaseInput(V2Model):
    invoice_id: Optional[StrictStr] = None
    reason: Optional[
        Literal[
            "duplicated_charge",
            "product_unsatisfactory",
            "order_change",
            "order_cancellation",
            "fraudulent_charge",
            "other",
        ]
    ] = None
    description: Optional[StrictStr] = None
    credit_amount_cents: Optional[StrictInt] = None
    refund_amount_cents: Optional[StrictInt] = None
    offset_amount_cents: Optional[StrictInt] = None
    metadata: Optional[Dict[str, Optional[StrictStr]]] = None
    items: Optional[List["CreditNoteItemInput"]] = None


class CreditNoteCreateInput(V2Model):
    credit_note: "CreditNoteCreate" = Field(...)


class CreditNote(V2ResponseModel):
    credit_note: "CreditNoteObject" = Field(...)


class CreditNoteUpdateInput(V2Model):
    credit_note: "CreditNoteUpdate" = Field(...)


class CreditNoteEstimateInput(V2Model):
    credit_note: "CreditNoteEstimate" = Field(...)


class EstimatedCreditNoteObject(V2ResponseModel):
    lago_invoice_id: StrictStr = Field(...)
    invoice_number: StrictStr = Field(...)
    currency: StrictStr = Field(...)
    sub_total_excluding_taxes_amount_cents: StrictInt = Field(...)
    taxes_amount_cents: StrictInt = Field(...)
    sub_total_including_taxes_amount_cents: StrictInt = Field(...)
    total_amount_cents: StrictInt = Field(...)
    max_creditable_amount_cents: StrictInt = Field(...)
    max_refundable_amount_cents: StrictInt = Field(...)
    items: List["CreditNoteItemObject"] = Field(...)
    applied_taxes: List["CreditNoteAppliedTaxObject"] = Field(...)


class EstimatedCreditNote(V2ResponseModel):
    estimated_credit_note: "EstimatedCreditNoteObject" = Field(...)


class MetadataInput(V2Model):
    metadata: Optional[Dict[str, Optional[StrictStr]]] = None


class Metadata(V2ResponseModel):
    metadata: Optional[Dict[str, Any]] = Field(...)


class ShippingAddressObject(V2ResponseModel):
    address_line1: Optional[StrictStr] = Field(...)
    address_line2: Optional[StrictStr] = Field(...)
    city: Optional[StrictStr] = Field(...)
    zipcode: Optional[StrictStr] = Field(...)
    state: Optional[StrictStr] = Field(...)
    country: Optional[StrictStr] = Field(...)


class CustomerMetadataObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    key: StrictStr = Field(...)
    value: StrictStr = Field(...)
    display_on_invoice: StrictBool = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)


class IntegrationCustomerObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    external_customer_id: Optional[StrictStr] = Field(...)
    type: Optional[StrictStr] = Field(...)
    integration_code: Optional[StrictStr] = Field(...)
    code: Optional[StrictStr] = Field(...)
    is_default: StrictBool = Field(...)
    category: Optional[StrictStr] = Field(...)


class CustomerEndpointObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    billing_entity_code: StrictStr = Field(...)
    external_id: StrictStr = Field(...)
    account_type: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    firstname: Optional[StrictStr] = Field(...)
    lastname: Optional[StrictStr] = Field(...)
    customer_type: Optional[StrictStr] = Field(...)
    sequential_id: Optional[StrictInt] = Field(...)
    slug: Optional[StrictStr] = Field(...)
    country: Optional[StrictStr] = Field(...)
    address_line1: Optional[StrictStr] = Field(...)
    address_line2: Optional[StrictStr] = Field(...)
    state: Optional[StrictStr] = Field(...)
    zipcode: Optional[StrictStr] = Field(...)
    email: Optional[StrictStr] = Field(...)
    city: Optional[StrictStr] = Field(...)
    url: Optional[StrictStr] = Field(...)
    phone: Optional[StrictStr] = Field(...)
    logo_url: Optional[StrictStr] = Field(...)
    legal_name: Optional[StrictStr] = Field(...)
    legal_number: Optional[StrictStr] = Field(...)
    currency: Optional[StrictStr] = Field(...)
    tax_identification_number: Optional[StrictStr] = Field(...)
    timezone: Optional[StrictStr] = Field(...)
    applicable_timezone: StrictStr = Field(...)
    external_salesforce_id: Optional[StrictStr] = Field(...)
    finalize_zero_amount_invoice: StrictStr = Field(...)
    skip_invoice_custom_sections: StrictBool = Field(...)
    invoice_grace_period: Optional[StrictInt] = Field(...)
    periodic_invoice_issuing_date_anchor: Optional[StrictStr] = Field(...)
    periodic_invoice_issuing_date_adjustment: Optional[StrictStr] = Field(...)
    payment_provider: Optional[StrictStr] = Field(...)
    payment_provider_code: Optional[StrictStr] = Field(...)
    provider_customer_id: Optional[StrictStr] = Field(...)
    provider_payment_methods: Optional[List[StrictStr]] = Field(...)
    document_locale: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    x402_agent_address: Optional[StrictStr] = None
    shipping_address: "ShippingAddressObject" = Field(...)
    metadata: Optional[List["CustomerMetadataObject"]] = None
    taxes: Optional[List["TaxObject"]] = None
    integration_customers: Optional[List["IntegrationCustomerObject"]] = None


class CustomersPaginated(V2ResponseModel):
    customers: List["CustomerEndpointObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ShippingAddressInput(V2Model):
    address_line1: Optional[StrictStr] = None
    address_line2: Optional[StrictStr] = None
    city: Optional[StrictStr] = None
    zipcode: Optional[StrictStr] = None
    state: Optional[StrictStr] = None
    country: Optional[StrictStr] = None


class CustomerBaseInput(V2Model):
    external_id: Optional[StrictStr] = None
    name: Optional[StrictStr] = None
    firstname: Optional[StrictStr] = None
    lastname: Optional[StrictStr] = None
    customer_type: Optional[Literal["company", "individual"]] = None
    account_type: Optional[Literal["customer", "partner"]] = None
    email: Optional[StrictStr] = None
    phone: Optional[StrictStr] = None
    url: Optional[StrictStr] = None
    logo_url: Optional[StrictStr] = None
    address_line1: Optional[StrictStr] = None
    address_line2: Optional[StrictStr] = None
    city: Optional[StrictStr] = None
    state: Optional[StrictStr] = None
    zipcode: Optional[StrictStr] = None
    country: Optional[StrictStr] = None
    legal_name: Optional[StrictStr] = None
    legal_number: Optional[StrictStr] = None
    tax_identification_number: Optional[StrictStr] = None
    currency: Optional[StrictStr] = None
    timezone: Optional[StrictStr] = None
    finalize_zero_amount_invoice: Optional[Literal["inherit", "skip", "finalize"]] = None
    skip_invoice_custom_sections: Optional[StrictBool] = None
    external_salesforce_id: Optional[StrictStr] = None
    billing_entity_code: Optional[StrictStr] = None
    invoice_grace_period: Optional[StrictInt] = None
    payment_provider: Optional[StrictStr] = None
    payment_provider_code: Optional[StrictStr] = None
    provider_customer_id: Optional[StrictStr] = None
    provider_payment_methods: Optional[List[StrictStr]] = None
    document_locale: Optional[StrictStr] = None
    periodic_invoice_issuing_date_anchor: Optional[Literal["current_period_end", "next_period_start"]] = None
    periodic_invoice_issuing_date_adjustment: Optional[Literal["keep_anchor", "align_with_finalization_date"]] = None
    sync: Optional[StrictBool] = None
    sync_with_provider: Optional[StrictBool] = None
    shipping_address: Optional["ShippingAddressInput"] = None
    tax_codes: Optional[List[StrictStr]] = None
    invoice_custom_section_codes: Optional[List[StrictStr]] = None
    metadata: Optional[List[Union["CustomerBaseInputMetadataItemVariant1", Any]]] = None
    integration_customers: Optional[List["CustomerBaseInputIntegrationCustomersItem"]] = None


class CustomerBaseInputMetadataItemVariant1(V2Model):
    id: StrictStr = Field(...)


class CustomerBaseInputIntegrationCustomersItem(V2Model):
    id: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    external_customer_id: Optional[StrictStr] = None
    integration_type: Literal["netsuite", "okta", "anrok", "avalara", "xero", "quickbooks", "hubspot", "salesforce"] = (
        Field(...)
    )
    integration_code: Optional[StrictStr] = None
    subsidiary_id: Optional[StrictStr] = None
    sync_with_provider: Optional[StrictBool] = None
    targeted_object: Optional[StrictStr] = None


class CustomerCreateInput(V2Model):
    customer: "CustomerCreate" = Field(...)


class Customer(V2ResponseModel):
    customer: "CustomerEndpointObject" = Field(...)


class CustomerUpdateInput(V2Model):
    customer: "CustomerUpdate" = Field(...)


class OrganizationObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: StrictStr = Field(...)
    slug: StrictStr = Field(...)
    email: Optional[StrictStr] = Field(...)
    events_store: StrictStr = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)


class Organization(V2ResponseModel):
    organization: "OrganizationObject" = Field(...)


class OrganizationUpdateInput(V2Model):
    organization: "OrganizationUpdate" = Field(...)


class BillingEntityObject(V2ResponseModel):
    code: StrictStr = Field(...)
    name: StrictStr = Field(...)
    default_currency: StrictStr = Field(...)
    country: Optional[StrictStr] = Field(...)
    address_line1: Optional[StrictStr] = Field(...)
    address_line2: Optional[StrictStr] = Field(...)
    phone: Optional[StrictStr] = Field(...)
    city: Optional[StrictStr] = Field(...)
    state: Optional[StrictStr] = Field(...)
    zipcode: Optional[StrictStr] = Field(...)
    einvoicing: StrictBool = Field(...)
    email: Optional[StrictStr] = Field(...)
    legal_name: Optional[StrictStr] = Field(...)
    legal_number: Optional[StrictStr] = Field(...)
    timezone: StrictStr = Field(...)
    email_settings: List[StrictStr] = Field(...)
    document_numbering: StrictStr = Field(...)
    document_number_prefix: Optional[StrictStr] = Field(...)
    tax_identification_number: Optional[StrictStr] = Field(...)
    finalize_zero_amount_invoice: StrictBool = Field(...)
    invoice_footer: Optional[StrictStr] = Field(...)
    invoice_grace_period: StrictInt = Field(...)
    document_locale: StrictStr = Field(...)
    eu_tax_management: Optional[StrictBool] = Field(...)
    periodic_invoice_issuing_date_anchor: Optional[StrictStr] = Field(...)
    periodic_invoice_issuing_date_adjustment: Optional[StrictStr] = Field(...)
    lago_id: StrictStr = Field(...)
    is_default: StrictBool = Field(...)
    logo_url: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    archived_at: Optional[StrictStr] = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    taxes: Optional[List["TaxObject"]] = None
    selected_invoice_custom_sections: Optional[List["InvoiceCustomSectionObject"]] = None


class BillingEntitiesPaginated(V2ResponseModel):
    billing_entities: List["BillingEntityObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class BillingEntityBaseInput(V2Model):
    code: Optional[StrictStr] = None
    name: Optional[StrictStr] = None
    default_currency: Optional[StrictStr] = None
    country: Optional[StrictStr] = None
    address_line1: Optional[StrictStr] = None
    address_line2: Optional[StrictStr] = None
    phone: Optional[StrictStr] = None
    city: Optional[StrictStr] = None
    state: Optional[StrictStr] = None
    zipcode: Optional[StrictStr] = None
    einvoicing: Optional[StrictBool] = None
    email: Optional[StrictStr] = None
    legal_name: Optional[StrictStr] = None
    legal_number: Optional[StrictStr] = None
    timezone: Optional[StrictStr] = None
    email_settings: Optional[List[StrictStr]] = None
    document_numbering: Optional[Literal["per_customer", "per_billing_entity"]] = None
    document_number_prefix: Optional[StrictStr] = None
    tax_identification_number: Optional[StrictStr] = None
    finalize_zero_amount_invoice: Optional[StrictBool] = None
    invoice_footer: Optional[StrictStr] = None
    invoice_grace_period: Optional[StrictInt] = None
    document_locale: Optional[StrictStr] = None
    eu_tax_management: Optional[StrictBool] = None
    periodic_invoice_issuing_date_anchor: Optional[Literal["current_period_end", "next_period_start"]] = None
    periodic_invoice_issuing_date_adjustment: Optional[Literal["keep_anchor", "align_with_finalization_date"]] = None
    logo: Optional[StrictStr] = None
    tax_codes: Optional[List[StrictStr]] = None
    invoice_custom_section_codes: Optional[List[StrictStr]] = None


class BillingEntityCreateInput(V2Model):
    billing_entity: "BillingEntityCreate" = Field(...)


class BillingEntity(V2ResponseModel):
    billing_entity: "BillingEntityObject" = Field(...)


class BillingEntityUpdateInput(V2Model):
    billing_entity: "BillingEntityUpdate" = Field(...)


class BillableMetricFilterObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    key: StrictStr = Field(...)
    values: List[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class BillableMetricEndpointObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: StrictStr = Field(...)
    code: StrictStr = Field(...)
    description: Optional[StrictStr] = Field(...)
    aggregation_type: StrictStr = Field(...)
    weighted_interval: Optional[StrictStr] = Field(...)
    recurring: StrictBool = Field(...)
    rounding_function: Optional[StrictStr] = Field(...)
    rounding_precision: Optional[StrictInt] = Field(...)
    field_name: Optional[StrictStr] = Field(...)
    expression: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    filters: Optional[List["BillableMetricFilterObject"]] = None


class BillableMetricsPaginated(V2ResponseModel):
    billable_metrics: List["BillableMetricEndpointObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class BillableMetricBaseInput(V2Model):
    name: Optional[StrictStr] = None
    code: Optional[StrictStr] = None
    description: Optional[StrictStr] = None
    field_name: Optional[StrictStr] = None
    expression: Optional[StrictStr] = None
    rounding_precision: Optional[StrictInt] = None
    aggregation_type: Optional[
        Literal["count_agg", "sum_agg", "max_agg", "unique_count_agg", "weighted_sum_agg", "latest_agg"]
    ] = None
    weighted_interval: Optional[Literal["seconds"]] = None
    recurring: Optional[StrictBool] = None
    rounding_function: Optional[Literal["ceil", "floor", "round"]] = None
    filters: Optional[List["BillableMetricBaseInputFiltersItem"]] = None


class BillableMetricBaseInputFiltersItem(V2Model):
    key: StrictStr = Field(...)
    values: List[StrictStr] = Field(...)


class BillableMetricCreateInput(V2Model):
    billable_metric: "BillableMetricCreate" = Field(...)


class BillableMetric(V2ResponseModel):
    billable_metric: "BillableMetricEndpointObject" = Field(...)


class BillableMetricUpdateInput(V2Model):
    billable_metric: "BillableMetricUpdate" = Field(...)


class EventObject(V2ResponseModel):
    transaction_id: StrictStr = Field(...)
    external_contract_id: Optional[StrictStr] = Field(...)
    code: StrictStr = Field(...)
    precise_total_amount_cents: Optional[StrictStr] = Field(...)
    properties: Dict[str, Any] = Field(...)
    timestamp: StrictStr = Field(...)


class EventsPaginated(V2ResponseModel):
    events: List["EventObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class EventInput(V2Model):
    transaction_id: StrictStr = Field(...)
    code: StrictStr = Field(...)
    external_contract_id: Optional[StrictStr] = None
    timestamp: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    precise_total_amount_cents: Optional[Union[Union[StrictInt, StrictFloat], StrictStr]] = None
    properties: Optional[Dict[str, Any]] = None


class EventCreateInput(V2Model):
    event: "EventCreate" = Field(...)


class Event(V2ResponseModel):
    event: "EventObject" = Field(...)


class EventBatchCreateInput(V2Model):
    events: List["EventInput"] = Field(...)


class EventsCollection(V2ResponseModel):
    events: List["EventObject"] = Field(...)


class CheckoutUrlObject(V2ResponseModel):
    lago_customer_id: StrictStr = Field(...)
    external_customer_id: StrictStr = Field(...)
    payment_provider: StrictStr = Field(...)
    payment_provider_code: StrictStr = Field(...)
    checkout_url: StrictStr = Field(...)


class CheckoutUrl(V2ResponseModel):
    checkout_url: "CheckoutUrlObject" = Field(...)


class PaymentMethodObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_customer_id: StrictStr = Field(...)
    external_customer_id: StrictStr = Field(...)
    is_default: StrictBool = Field(...)
    payment_provider_code: Optional[StrictStr] = Field(...)
    payment_provider_name: Optional[StrictStr] = Field(...)
    payment_provider_type: Optional[StrictStr] = Field(...)
    provider_method_id: StrictStr = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class PaymentMethodsPaginated(V2ResponseModel):
    payment_methods: List["PaymentMethodObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class PaymentMethod(V2ResponseModel):
    payment_method: "PaymentMethodObject" = Field(...)


class ActivityLogObject(V2ResponseModel):
    activity_id: StrictStr = Field(...)
    activity_type: StrictStr = Field(...)
    activity_source: StrictStr = Field(...)
    activity_object: Dict[str, Any] = Field(...)
    activity_object_changes: Dict[str, Any] = Field(...)
    user_email: Optional[StrictStr] = Field(...)
    resource_id: StrictStr = Field(...)
    resource_type: StrictStr = Field(...)
    external_customer_id: Optional[StrictStr] = Field(...)
    external_subscription_id: Optional[StrictStr] = Field(...)
    logged_at: StrictStr = Field(...)
    created_at: StrictStr = Field(...)


class ActivityLogsPaginated(V2ResponseModel):
    activity_logs: List["ActivityLogObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ActivityLog(V2ResponseModel):
    activity_log: "ActivityLogObject" = Field(...)


class ApiLogObject(V2ResponseModel):
    request_id: StrictStr = Field(...)
    client: StrictStr = Field(...)
    http_method: StrictStr = Field(...)
    http_status: StrictInt = Field(...)
    request_origin: StrictStr = Field(...)
    request_path: StrictStr = Field(...)
    request_body: Dict[str, Any] = Field(...)
    request_response: Dict[str, Any] = Field(...)
    api_version: StrictStr = Field(...)
    logged_at: StrictStr = Field(...)
    created_at: StrictStr = Field(...)


class ApiLogsPaginated(V2ResponseModel):
    api_logs: List["ApiLogObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ApiLog(V2ResponseModel):
    api_log: "ApiLogObject" = Field(...)


class SecurityLogObject(V2ResponseModel):
    log_id: StrictStr = Field(...)
    log_type: StrictStr = Field(...)
    log_event: StrictStr = Field(...)
    user_email: Optional[StrictStr] = Field(...)
    resources: Dict[str, Any] = Field(...)
    device_info: Dict[str, Any] = Field(...)
    logged_at: StrictStr = Field(...)
    created_at: StrictStr = Field(...)


class SecurityLogsPaginated(V2ResponseModel):
    security_logs: List["SecurityLogObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class SecurityLog(V2ResponseModel):
    security_log: "SecurityLogObject" = Field(...)


class WebhookEndpointSigningKeyObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    secret_key: StrictStr = Field(..., repr=False)
    created_at: StrictStr = Field(...)


class WebhookEndpointObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    webhook_url: StrictStr = Field(...)
    signature_algo: StrictStr = Field(...)
    event_types: Optional[List[StrictStr]] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    signing_keys: Optional[List["WebhookEndpointSigningKeyObject"]] = None


class WebhookEndpointsPaginated(V2ResponseModel):
    webhook_endpoints: List["WebhookEndpointObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class WebhookEndpointBaseInput(V2Model):
    name: Optional[StrictStr] = None
    webhook_url: Optional[StrictStr] = None
    signature_algo: Optional[Literal["standard_webhooks"]] = None
    event_types: Optional[List[Union["WebhookEventTypeEnum", Literal["*"]]]] = None


class WebhookEndpointCreateInput(V2Model):
    webhook_endpoint: "WebhookEndpointCreate" = Field(...)


class WebhookEndpoint(V2ResponseModel):
    webhook_endpoint: "WebhookEndpointObject" = Field(...)


class WebhookEndpointUpdateInput(V2Model):
    webhook_endpoint: "WebhookEndpointUpdate" = Field(...)


class FeaturePrivilegeObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    feature_code: StrictStr = Field(...)
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    value_type: StrictStr = Field(...)
    select_options: Optional[List[StrictStr]] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class FeatureObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    description: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    privileges: Optional[List["FeaturePrivilegeObject"]] = None


class FeaturesPaginated(V2ResponseModel):
    features: List["FeatureObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class FeaturePrivilegeBaseInput(V2Model):
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = None
    value_type: Optional[Literal["integer", "string", "boolean", "select"]] = None
    select_options: Optional[List[StrictStr]] = None


class FeatureCreateInput(V2Model):
    feature: "FeatureCreate" = Field(...)


class Feature(V2ResponseModel):
    feature: "FeatureObject" = Field(...)


class FeatureUpdateInput(V2Model):
    feature: "FeatureUpdate" = Field(...)


class FeaturePrivilegesCollection(V2ResponseModel):
    privileges: List["FeaturePrivilegeObject"] = Field(...)


class FeaturePrivilegeCreateInput(V2Model):
    privilege: "FeaturePrivilegeCreate" = Field(...)


class FeaturePrivilege(V2ResponseModel):
    privilege: "FeaturePrivilegeObject" = Field(...)


class FeaturePrivilegeUpdateInput(V2Model):
    privilege: "FeaturePrivilegeUpdate" = Field(...)


class CatalogWalletSelectorObjectVariant1(V2ResponseModel):
    type: Literal["fee_type"] = Field(...)
    code: StrictStr = Field(...)


class CatalogWalletSelectorObjectVariant2(V2ResponseModel):
    type: Literal["product_category"] = Field(...)
    code: StrictStr = Field(...)


class CatalogWalletSelectorObjectVariant3(V2ResponseModel):
    type: Literal["product"] = Field(...)
    code: StrictStr = Field(...)
    with_product_filters: StrictBool = Field(...)


class CatalogWalletSelectorObjectVariant4(V2ResponseModel):
    type: Literal["product_filters"] = Field(...)
    code: StrictStr = Field(...)
    product_code: StrictStr = Field(...)


class CatalogWalletAppliesToObject(V2ResponseModel):
    include: List["CatalogWalletSelectorObject"] = Field(...)


class PlanWalletObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    plan_code: StrictStr = Field(...)
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    invoice_display_name: Optional[StrictStr] = Field(...)
    currency: StrictStr = Field(...)
    tax_application: StrictStr = Field(...)
    priority: StrictInt = Field(...)
    top_up_min_amount_cents: Optional[StrictInt] = Field(...)
    top_up_max_amount_cents: Optional[StrictInt] = Field(...)
    applies_to: "CatalogWalletAppliesToObject" = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    taxes: Optional[List["TaxObject"]] = None
    metadata: Optional[Dict[str, Any]] = None


class PlanWalletsPaginated(V2ResponseModel):
    plan_wallets: List["PlanWalletObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class CatalogWalletSelectorInput(V2Model):
    type: Literal["fee_type", "product_category", "product", "product_filters"] = Field(...)
    code: StrictStr = Field(...)
    product_code: Optional[StrictStr] = None
    with_product_filters: Optional[StrictBool] = None


class CatalogWalletAppliesToInput(V2Model):
    include: Optional[List["CatalogWalletSelectorInput"]] = None


class PlanWalletCreateInput(V2Model):
    plan_wallet: "PlanWalletCreate" = Field(...)


class PlanWallet(V2ResponseModel):
    plan_wallet: "PlanWalletObject" = Field(...)


class PlanWalletUpdateInput(V2Model):
    plan_wallet: "PlanWalletUpdate" = Field(...)


class ContractWalletObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_contract_id: StrictStr = Field(...)
    external_contract_id: StrictStr = Field(...)
    contract_code: Optional[StrictStr] = Field(...)
    external_customer_id: StrictStr = Field(...)
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    invoice_display_name: Optional[StrictStr] = Field(...)
    currency: StrictStr = Field(...)
    tax_application: StrictStr = Field(...)
    priority: StrictInt = Field(...)
    top_up_min_amount_cents: Optional[StrictInt] = Field(...)
    top_up_max_amount_cents: Optional[StrictInt] = Field(...)
    applies_to: "CatalogWalletAppliesToObject" = Field(...)
    balance_cents: StrictInt = Field(...)
    ongoing_balance_cents: StrictInt = Field(...)
    last_ongoing_balance_sync_at: Optional[StrictStr] = Field(...)
    terminated_at: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)
    taxes: Optional[List["TaxObject"]] = None
    metadata: Optional[Dict[str, Any]] = None


class ContractWalletsPaginated(V2ResponseModel):
    contract_wallets: List["ContractWalletObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ContractWalletCreateInput(V2Model):
    contract_wallet: "ContractWalletCreate" = Field(...)


class ContractWallet(V2ResponseModel):
    contract_wallet: "ContractWalletObject" = Field(...)


class ContractWalletUpdateInput(V2Model):
    contract_wallet: "ContractWalletUpdate" = Field(...)


class ContractWalletTransactionObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_wallet_id: StrictStr = Field(...)
    wallet_code: StrictStr = Field(...)
    lago_invoice_id: Optional[StrictStr] = Field(...)
    lago_credit_allocation_id: Optional[StrictStr] = Field(...)
    credit_allocation_code: Optional[StrictStr] = Field(...)
    direction: StrictStr = Field(...)
    status: StrictStr = Field(...)
    reason: StrictStr = Field(...)
    allocation_type: Optional[StrictStr] = Field(...)
    currency: StrictStr = Field(...)
    purchase_amount_cents: Optional[StrictInt] = Field(...)
    credit_amount_cents: StrictInt = Field(...)
    remaining_credit_amount_cents: Optional[StrictInt] = Field(...)
    priority: Optional[StrictInt] = Field(...)
    settled_at: Optional[StrictStr] = Field(...)
    failed_at: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)


class ContractWalletTransactionsPaginated(V2ResponseModel):
    wallet_transactions: List["ContractWalletTransactionObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ContractWalletTransaction(V2ResponseModel):
    wallet_transaction: "ContractWalletTransactionObject" = Field(...)


class AlertThresholdObject(V2ResponseModel):
    code: Optional[StrictStr] = Field(...)
    value: StrictStr = Field(...)
    recurring: StrictBool = Field(...)
    notify_on: List[StrictStr] = Field(...)


class CatalogWalletAlertObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    lago_wallet_id: StrictStr = Field(...)
    wallet_code: StrictStr = Field(...)
    currency: StrictStr = Field(...)
    plan_code: Optional[StrictStr] = Field(...)
    lago_contract_id: Optional[StrictStr] = Field(...)
    external_contract_id: Optional[StrictStr] = Field(...)
    contract_code: Optional[StrictStr] = Field(...)
    external_customer_id: Optional[StrictStr] = Field(...)
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    alert_type: StrictStr = Field(...)
    direction: StrictStr = Field(...)
    thresholds: List["AlertThresholdObject"] = Field(...)
    previous_value: Optional[StrictStr] = Field(...)
    last_processed_at: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)


class CatalogWalletAlertsCollection(V2ResponseModel):
    alerts: List["CatalogWalletAlertObject"] = Field(...)


class CatalogWalletAlertThresholdInput(V2Model):
    code: Optional[StrictStr] = None
    value: Union[StrictInt, StrictStr] = Field(...)
    recurring: Optional[StrictBool] = None
    notify_on: Optional[List[Literal["triggered", "resolved"]]] = None


class CatalogWalletAlertCreateInput(V2Model):
    alert: "CatalogWalletAlertCreate" = Field(...)


class CatalogWalletAlert(V2ResponseModel):
    alert: "CatalogWalletAlertObject" = Field(...)


class CatalogWalletAlertUpdateInput(V2Model):
    alert: "CatalogWalletAlertUpdate" = Field(...)


class ContractAlertScopeObjectVariant1(V2ResponseModel):
    type: Literal["contract"] = Field(...)
    product_code: StrictStr = Field(...)
    product_filter_codes: List[StrictStr] = Field(...)


class ContractAlertScopeObjectVariant2(V2ResponseModel):
    type: Literal["contract"] = Field(...)
    product_code: StrictStr = Field(...)
    with_product_filters: StrictBool = Field(...)


class ContractAlertWindowObject(V2ResponseModel):
    type: StrictStr = Field(...)


class ContractAlertObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    external_contract_id: StrictStr = Field(...)
    code: StrictStr = Field(...)
    name: Optional[StrictStr] = Field(...)
    alert_type: StrictStr = Field(...)
    scope: List["ContractAlertScopeObject"] = Field(...)
    window: Optional["ContractAlertWindowObject"] = None
    direction: StrictStr = Field(...)
    thresholds: List["AlertThresholdObject"] = Field(...)
    previous_value: StrictStr = Field(...)
    last_processed_at: Optional[StrictStr] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class ContractAlertsPaginated(V2ResponseModel):
    alerts: List["ContractAlertObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ContractAlertScopeInput(V2Model):
    type: Literal["contract"] = Field(...)
    product_code: StrictStr = Field(...)
    product_filter_codes: Optional[List[StrictStr]] = None
    with_product_filters: Optional[StrictBool] = None


class ContractAlertWindowInput(V2Model):
    type: Literal["contract_interval", "lifetime"] = Field(...)


class AlertThresholdInput(V2Model):
    code: Optional[StrictStr] = None
    value: Union[Union[StrictInt, StrictFloat], StrictStr] = Field(...)
    recurring: Optional[StrictBool] = None
    notify_on: Optional[List[Literal["triggered", "resolved"]]] = None


class ContractAlertCreateInput(V2Model):
    alert: "ContractAlertCreate" = Field(...)


class ContractAlert(V2ResponseModel):
    alert: "ContractAlertObject" = Field(...)


class ContractAlertUpdateInput(V2Model):
    alert: "ContractAlertUpdate" = Field(...)


class PlanEntitlementValueObject(V2ResponseModel):
    privilege_code: StrictStr = Field(...)
    value: Optional[Union[StrictStr, StrictInt, StrictBool]] = Field(...)


class PlanEntitlementObject(V2ResponseModel):
    lago_id: StrictStr = Field(...)
    plan_code: Optional[StrictStr] = Field(...)
    feature_code: StrictStr = Field(...)
    values: List["PlanEntitlementValueObject"] = Field(...)
    created_at: StrictStr = Field(...)
    updated_at: StrictStr = Field(...)
    deleted_at: Optional[StrictStr] = Field(...)


class PlanEntitlementsCollection(V2ResponseModel):
    plan_entitlements: List["PlanEntitlementObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class EntitlementValueCreate(V2Model):
    privilege_code: StrictStr = Field(...)
    value: Union[StrictStr, StrictInt, StrictBool] = Field(...)


class EntitlementCreate(V2Model):
    feature_code: StrictStr = Field(...)
    values: Optional[List["EntitlementValueCreate"]] = None


class EntitlementCreateInput(V2Model):
    entitlement: "EntitlementCreate" = Field(...)


class PlanEntitlement(V2ResponseModel):
    plan_entitlement: "PlanEntitlementObject" = Field(...)


class PlanEntitlementValueInput(V2Model):
    value: Union[StrictStr, StrictInt, StrictBool] = Field(...)


class ContractEntitlementValueObject(V2ResponseModel):
    privilege_code: StrictStr = Field(...)
    value: Optional[Union[StrictStr, StrictInt, StrictBool]] = Field(...)
    plan_value: Optional[Union[StrictStr, StrictInt, StrictBool]] = Field(...)
    source: StrictStr = Field(...)


class ContractEntitlementObject(V2ResponseModel):
    lago_contract_id: StrictStr = Field(...)
    feature_code: StrictStr = Field(...)
    source: StrictStr = Field(...)
    values: List["ContractEntitlementValueObject"] = Field(...)


class ContractEntitlementsCollection(V2ResponseModel):
    contract_entitlements: List["ContractEntitlementObject"] = Field(...)
    meta: "CursorPaginationMeta" = Field(...)


class ContractEntitlement(V2ResponseModel):
    contract_entitlement: "ContractEntitlementObject" = Field(...)


class ContractEntitlementValueInput(V2Model):
    value: Optional[Union[StrictStr, StrictInt, StrictBool]] = Field(...)


for _model in (
    TaxCreate,
    TaxUpdate,
    ProductCategoryCreate,
    ProductCategoryUpdate,
    ProductCreate,
    ProductUpdate,
    ProductFilterCreate,
    ProductFilterUpdate,
    RateCardCreate,
    RateCardCreateRatesItem,
    RateCardUpdate,
    RateCardRateCreate,
    RateCardRateUpdate,
    CatalogPlanCreate,
    CatalogPlanUpdate,
    PlanAppliedRateCardCreate,
    PlanAppliedRateCardCreateRatePhasesItem,
    PlanAppliedRateCardUpdate,
    RatePhaseCreate,
    RatePhaseUpdate,
    ContractAppliedRateCardCreate,
    ContractAppliedRateCardCreateRatePhasesItem,
    ContractAppliedRateCardUpdate,
    ContractCreate,
    ContractCreateInvoiceCustomSection,
    ContractUpdate,
    ContractUpdateInvoiceCustomSection,
    InvoiceUpdate,
    FeeUpdate,
    PaymentCreate,
    PaymentRequestCreate,
    CreditNoteCreate,
    CreditNoteUpdate,
    CreditNoteEstimate,
    CustomerCreate,
    CustomerCreateMetadataItemVariant1,
    CustomerCreateIntegrationCustomersItem,
    CustomerUpdate,
    CustomerUpdateMetadataItemVariant1,
    CustomerUpdateIntegrationCustomersItem,
    OrganizationUpdate,
    BillingEntityCreate,
    BillingEntityUpdate,
    BillableMetricCreate,
    BillableMetricCreateFiltersItem,
    BillableMetricUpdate,
    BillableMetricUpdateFiltersItem,
    EventCreate,
    WebhookEndpointCreate,
    WebhookEndpointUpdate,
    FeatureCreate,
    FeatureUpdate,
    FeaturePrivilegeCreate,
    FeaturePrivilegeUpdate,
    PlanWalletCreate,
    PlanWalletUpdate,
    ContractWalletCreate,
    ContractWalletUpdate,
    CatalogWalletAlertCreate,
    CatalogWalletAlertUpdate,
    ContractAlertCreate,
    ContractAlertUpdate,
    TaxObject,
    CursorPaginationMeta,
    TaxesPaginated,
    ApiError,
    ApiErrorDetailsItem,
    ApiErrorDetailsItemMeta,
    TaxBaseInput,
    TaxCreateInput,
    Tax,
    TaxUpdateInput,
    ProductCategoryObject,
    ProductCategoriesPaginated,
    ProductCategoryBaseInput,
    ProductCategoryCreateInput,
    ProductCategory,
    ProductCategoryUpdateInput,
    BillableMetricObject,
    ProductObject,
    ProductsPaginated,
    ProductBaseInput,
    ProductCreateInput,
    Product,
    ProductUpdateInput,
    ProductFilterValueObject,
    ProductFilterObject,
    ProductFiltersPaginated,
    ProductFilterValueInput,
    ProductFilterBaseInput,
    ProductFilterCreateInput,
    ProductFilter,
    ProductFilterUpdateInput,
    RateTierObject,
    RatePropertiesObject,
    RateCardRateObject,
    RateCardObject,
    RateCardsPaginated,
    RateTierInput,
    RatePropertiesInput,
    RateCardRateBaseInput,
    RateCardBaseInput,
    RateCardBaseInputRatesItem,
    RateCardCreateInput,
    RateCard,
    RateCardUpdateInput,
    RateCardRatesCollection,
    RateCardRateCreateInput,
    RateCardRate,
    RateCardRateUpdateInput,
    CatalogPlanObject,
    CatalogPlansPaginated,
    CatalogPlanBaseInput,
    CatalogPlanCreateInput,
    CatalogPlan,
    CatalogPlanUpdateInput,
    PlanAppliedRateCardObject,
    PlanAppliedRateCardsPaginated,
    RateOverrideInput,
    RatePhaseBaseInput,
    PlanAppliedRateCardBaseInput,
    PlanAppliedRateCardBaseInputRatePhasesItem,
    PlanAppliedRateCardCreateInput,
    PlanAppliedRateCard,
    PlanAppliedRateCardUpdateInput,
    RateOverrideObject,
    RatePhaseObject,
    PlanRatePhasesCollection,
    RatePhaseCreateInput,
    PlanRatePhase,
    RatePhaseUpdateInput,
    ContractAppliedRateCardObject,
    ContractAppliedRateCardsPaginated,
    ContractAppliedRateCardBaseInput,
    ContractAppliedRateCardBaseInputRatePhasesItem,
    ContractAppliedRateCardCreateInput,
    ContractAppliedRateCard,
    ContractAppliedRateCardUpdateInput,
    ContractRatePhasesCollection,
    ContractRatePhase,
    CustomerObject,
    InvoiceCustomSectionObject,
    ContractObject,
    ContractsPaginated,
    ContractBaseInput,
    ContractBaseInputInvoiceCustomSection,
    ContractCreateInput,
    Contract,
    ContractUpdateInput,
    RateCardUsageSegmentObject,
    RateCardUsageObject,
    ContractUsageObject,
    ContractUsage,
    FeePricingUnitDetailsObject,
    FeeAppliedTaxObject,
    InvoiceObject,
    FeeObject,
    InvoiceAppliedTaxObject,
    AppliedInvoiceCustomSectionObject,
    ErrorDetailObject,
    InvoicesPaginated,
    Invoice,
    InvoiceBaseInput,
    InvoiceUpdateInput,
    FeesPaginated,
    Fee,
    FeeBaseInput,
    FeeUpdateInput,
    VoidInvoiceInput,
    ResendEmailInput,
    PaymentMethodSelectionInput,
    RetryInvoicePaymentInput,
    InvoicePaymentUrlObject,
    InvoicePaymentUrl,
    PaymentObject,
    PaymentsPaginated,
    PaymentBaseInput,
    PaymentCreateInput,
    Payment,
    PaymentRequestObject,
    PaymentRequestsPaginated,
    PaymentRequestBaseInput,
    PaymentRequestCreateInput,
    PaymentRequest,
    PaymentReceiptObject,
    PaymentReceiptsPaginated,
    PaymentReceipt,
    CreditNoteItemObject,
    CreditNoteAppliedTaxObject,
    CreditNoteErrorDetailObject,
    CreditNoteObject,
    CreditNotesPaginated,
    CreditNoteItemInput,
    CreditNoteBaseInput,
    CreditNoteCreateInput,
    CreditNote,
    CreditNoteUpdateInput,
    CreditNoteEstimateInput,
    EstimatedCreditNoteObject,
    EstimatedCreditNote,
    MetadataInput,
    Metadata,
    ShippingAddressObject,
    CustomerMetadataObject,
    IntegrationCustomerObject,
    CustomerEndpointObject,
    CustomersPaginated,
    ShippingAddressInput,
    CustomerBaseInput,
    CustomerBaseInputMetadataItemVariant1,
    CustomerBaseInputIntegrationCustomersItem,
    CustomerCreateInput,
    Customer,
    CustomerUpdateInput,
    OrganizationObject,
    Organization,
    OrganizationUpdateInput,
    BillingEntityObject,
    BillingEntitiesPaginated,
    BillingEntityBaseInput,
    BillingEntityCreateInput,
    BillingEntity,
    BillingEntityUpdateInput,
    BillableMetricFilterObject,
    BillableMetricEndpointObject,
    BillableMetricsPaginated,
    BillableMetricBaseInput,
    BillableMetricBaseInputFiltersItem,
    BillableMetricCreateInput,
    BillableMetric,
    BillableMetricUpdateInput,
    EventObject,
    EventsPaginated,
    EventInput,
    EventCreateInput,
    Event,
    EventBatchCreateInput,
    EventsCollection,
    CheckoutUrlObject,
    CheckoutUrl,
    PaymentMethodObject,
    PaymentMethodsPaginated,
    PaymentMethod,
    ActivityLogObject,
    ActivityLogsPaginated,
    ActivityLog,
    ApiLogObject,
    ApiLogsPaginated,
    ApiLog,
    SecurityLogObject,
    SecurityLogsPaginated,
    SecurityLog,
    WebhookEndpointSigningKeyObject,
    WebhookEndpointObject,
    WebhookEndpointsPaginated,
    WebhookEndpointBaseInput,
    WebhookEndpointCreateInput,
    WebhookEndpoint,
    WebhookEndpointUpdateInput,
    FeaturePrivilegeObject,
    FeatureObject,
    FeaturesPaginated,
    FeaturePrivilegeBaseInput,
    FeatureCreateInput,
    Feature,
    FeatureUpdateInput,
    FeaturePrivilegesCollection,
    FeaturePrivilegeCreateInput,
    FeaturePrivilege,
    FeaturePrivilegeUpdateInput,
    CatalogWalletSelectorObjectVariant1,
    CatalogWalletSelectorObjectVariant2,
    CatalogWalletSelectorObjectVariant3,
    CatalogWalletSelectorObjectVariant4,
    CatalogWalletAppliesToObject,
    PlanWalletObject,
    PlanWalletsPaginated,
    CatalogWalletSelectorInput,
    CatalogWalletAppliesToInput,
    PlanWalletCreateInput,
    PlanWallet,
    PlanWalletUpdateInput,
    ContractWalletObject,
    ContractWalletsPaginated,
    ContractWalletCreateInput,
    ContractWallet,
    ContractWalletUpdateInput,
    ContractWalletTransactionObject,
    ContractWalletTransactionsPaginated,
    ContractWalletTransaction,
    AlertThresholdObject,
    CatalogWalletAlertObject,
    CatalogWalletAlertsCollection,
    CatalogWalletAlertThresholdInput,
    CatalogWalletAlertCreateInput,
    CatalogWalletAlert,
    CatalogWalletAlertUpdateInput,
    ContractAlertScopeObjectVariant1,
    ContractAlertScopeObjectVariant2,
    ContractAlertWindowObject,
    ContractAlertObject,
    ContractAlertsPaginated,
    ContractAlertScopeInput,
    ContractAlertWindowInput,
    AlertThresholdInput,
    ContractAlertCreateInput,
    ContractAlert,
    ContractAlertUpdateInput,
    PlanEntitlementValueObject,
    PlanEntitlementObject,
    PlanEntitlementsCollection,
    EntitlementValueCreate,
    EntitlementCreate,
    EntitlementCreateInput,
    PlanEntitlement,
    PlanEntitlementValueInput,
    ContractEntitlementValueObject,
    ContractEntitlementObject,
    ContractEntitlementsCollection,
    ContractEntitlement,
    ContractEntitlementValueInput,
):
    _model.update_forward_refs()
del _model
