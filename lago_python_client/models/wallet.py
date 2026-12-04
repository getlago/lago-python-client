from typing import Dict, List, Optional

from lago_python_client.base_model import BaseModel

from ..base_model import BaseResponseModel
from .invoice_custom_section import AppliedInvoiceCustomSections, InvoiceCustomSectionInput
from .payment_method import PaymentMethod
from .payment_term import PaymentTerm


class RecurringTransactionRule(BaseModel):
    lago_id: Optional[str]
    interval: Optional[str]
    threshold_credits: Optional[str]
    trigger: Optional[str]
    method: Optional[str]
    paid_credits: Optional[str]
    granted_credits: Optional[str]
    started_at: Optional[str]
    expiration_at: Optional[str]
    target_ongoing_balance: Optional[str]
    transaction_metadata: Optional[List[Dict[str, str]]]
    transaction_name: Optional[str]
    ignore_paid_top_up_limits: Optional[bool]
    grants_target_top_up: Optional[bool]
    purchase_order_number: Optional[str]
    payment_method: Optional[PaymentMethod]
    invoice_custom_section: Optional[InvoiceCustomSectionInput]


class RecurringTransactionRuleResponse(BaseModel):
    lago_id: Optional[str]
    interval: Optional[str]
    threshold_credits: Optional[str]
    trigger: Optional[str]
    method: Optional[str]
    paid_credits: Optional[str]
    granted_credits: Optional[str]
    started_at: Optional[str]
    expiration_at: Optional[str]
    status: Optional[str]
    target_ongoing_balance: Optional[str]
    created_at: Optional[str]
    transaction_metadata: Optional[List[Dict[str, str]]]
    transaction_name: Optional[str]
    ignore_paid_top_up_limits: Optional[bool]
    grants_target_top_up: Optional[bool]
    purchase_order_number: Optional[str]
    payment_method: Optional[PaymentMethod]
    applied_invoice_custom_sections: Optional[AppliedInvoiceCustomSections]


class RecurringTransactionRuleList(BaseModel):
    __root__: List[RecurringTransactionRule]


class RecurringTransactionRuleResponseList(BaseModel):
    __root__: List[RecurringTransactionRuleResponse]


class AppliesTo(BaseModel):
    fee_types: Optional[List[str]]
    billable_metric_codes: Optional[List[str]]


class Wallet(BaseModel):
    external_customer_id: Optional[str]
    rate_amount: Optional[str]
    name: Optional[str]
    code: Optional[str]
    priority: Optional[int]
    transaction_priority: Optional[int]
    paid_credits: Optional[str]
    granted_credits: Optional[str]
    expiration_at: Optional[str]
    currency: Optional[str]
    recurring_transaction_rules: Optional[RecurringTransactionRuleList]
    transaction_metadata: Optional[List[Dict[str, str]]]
    transaction_name: Optional[str]
    applies_to: Optional[AppliesTo]
    invoice_requires_successful_payment: Optional[bool]
    invoice_usage_on_expiration: Optional[bool]
    paid_top_up_max_amount_cents: Optional[int]
    paid_top_up_min_amount_cents: Optional[int]
    ignore_paid_top_up_limits_on_creation: Optional[bool]
    metadata: Optional[Dict[str, Optional[str]]]
    payment_method: Optional[PaymentMethod]
    payment_term: Optional[PaymentTerm]
    invoice_custom_section: Optional[InvoiceCustomSectionInput]
    billing_entity_code: Optional[str]
    purchase_order_number: Optional[str]


class WalletResponse(BaseResponseModel):
    lago_id: str
    lago_customer_id: str
    external_customer_id: str
    status: str
    currency: str
    name: Optional[str]
    code: Optional[str]
    priority: Optional[int]
    rate_amount: str
    credits_balance: str
    balance_cents: int
    consumed_credits: str
    created_at: str
    expiration_at: Optional[str]
    last_balance_sync_at: Optional[str]
    last_consumed_credit_at: Optional[str]
    terminated_at: Optional[str]
    recurring_transaction_rules: Optional[RecurringTransactionRuleResponseList]
    ongoing_balance_cents: int
    ongoing_usage_balance_cents: int
    credits_ongoing_balance: str
    credits_ongoing_usage_balance: str
    applies_to: Optional[AppliesTo]
    invoice_requires_successful_payment: Optional[bool]
    invoice_usage_on_expiration: Optional[bool]
    paid_top_up_max_amount_cents: Optional[int]
    paid_top_up_min_amount_cents: Optional[int]
    metadata: Optional[Dict[str, Optional[str]]]
    payment_method: Optional[PaymentMethod]
    payment_term: Optional[PaymentTerm]
    applied_invoice_custom_sections: Optional[AppliedInvoiceCustomSections]
    billing_entity_code: Optional[str]
    purchase_order_number: Optional[str]
