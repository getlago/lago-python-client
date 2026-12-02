"""CreditNote operations from the pinned OpenAPI v2 specification."""

from typing import Any, Dict, Mapping, Optional, Union

import httpx

from .. import models
from ..base_client import DEFAULT_TIMEOUT, BaseClient, Query


class CreditNoteClient(BaseClient):
    def find_all(self, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> Mapping[str, Any]:
        """GET /credit_notes."""
        return self._request("GET", "/credit_notes", models.CreditNotesPaginated, options=options, timeout=timeout)

    def create(
        self,
        input_object: Union[models.CreditNoteCreate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.CreditNoteObject:
        """POST /credit_notes."""
        return self._request(
            "POST",
            "/credit_notes",
            models.CreditNote,
            input_object=input_object,
            body_root="credit_note",
            result_key="credit_note",
            timeout=timeout,
        )

    def find(
        self, lago_id: str, options: Query = None, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> models.CreditNoteObject:
        """GET /credit_notes/{lago_id}."""
        return self._request(
            "GET",
            "/credit_notes/{lago_id}",
            models.CreditNote,
            result_key="credit_note",
            options=options,
            timeout=timeout,
            lago_id=lago_id,
        )

    def update(
        self,
        input_object: Union[models.CreditNoteUpdate, Mapping[str, Any]],
        lago_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.CreditNoteObject:
        """PUT /credit_notes/{lago_id}."""
        return self._request(
            "PUT",
            "/credit_notes/{lago_id}",
            models.CreditNote,
            input_object=input_object,
            body_root="credit_note",
            result_key="credit_note",
            timeout=timeout,
            lago_id=lago_id,
        )

    def patch(
        self,
        input_object: Union[models.CreditNoteUpdate, Mapping[str, Any]],
        lago_id: str,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.CreditNoteObject:
        """PATCH /credit_notes/{lago_id}."""
        return self._request(
            "PATCH",
            "/credit_notes/{lago_id}",
            models.CreditNote,
            input_object=input_object,
            body_root="credit_note",
            result_key="credit_note",
            timeout=timeout,
            lago_id=lago_id,
        )

    def estimate(
        self,
        input_object: Union[models.CreditNoteEstimate, Mapping[str, Any]],
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> models.EstimatedCreditNoteObject:
        """POST /credit_notes/estimate."""
        return self._request(
            "POST",
            "/credit_notes/estimate",
            models.EstimatedCreditNote,
            input_object=input_object,
            body_root="credit_note",
            result_key="estimated_credit_note",
            timeout=timeout,
        )

    def download_pdf(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.CreditNoteObject:
        """POST /credit_notes/{lago_id}/download_pdf."""
        return self._request(
            "POST",
            "/credit_notes/{lago_id}/download_pdf",
            models.CreditNote,
            result_key="credit_note",
            timeout=timeout,
            lago_id=lago_id,
        )

    def download_xml(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.CreditNoteObject:
        """POST /credit_notes/{lago_id}/download_xml."""
        return self._request(
            "POST",
            "/credit_notes/{lago_id}/download_xml",
            models.CreditNote,
            result_key="credit_note",
            timeout=timeout,
            lago_id=lago_id,
        )

    def resend_email(
        self,
        lago_id: str,
        input_object: Optional[Union[models.ResendEmailInput, Mapping[str, Any]]] = None,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> None:
        """POST /credit_notes/{lago_id}/resend_email."""
        return self._request(
            "POST",
            "/credit_notes/{lago_id}/resend_email",
            None,
            input_object=input_object,
            timeout=timeout,
            lago_id=lago_id,
        )

    def void(self, lago_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT) -> models.CreditNoteObject:
        """PUT /credit_notes/{lago_id}/void."""
        return self._request(
            "PUT",
            "/credit_notes/{lago_id}/void",
            models.CreditNote,
            result_key="credit_note",
            timeout=timeout,
            lago_id=lago_id,
        )

    def replace_metadata(
        self,
        credit_note_id: str,
        input_object: Optional[Mapping[str, Optional[str]]] = None,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> Optional[Dict[str, Any]]:
        """POST /credit_notes/{credit_note_id}/metadata."""
        return self._request(
            "POST",
            "/credit_notes/{credit_note_id}/metadata",
            models.Metadata,
            input_object=input_object,
            body_root="metadata",
            result_key="metadata",
            timeout=timeout,
            credit_note_id=credit_note_id,
        )

    def update_metadata(
        self,
        credit_note_id: str,
        input_object: Optional[Mapping[str, Optional[str]]] = None,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> Optional[Dict[str, Any]]:
        """PUT /credit_notes/{credit_note_id}/metadata."""
        return self._request(
            "PUT",
            "/credit_notes/{credit_note_id}/metadata",
            models.Metadata,
            input_object=input_object,
            body_root="metadata",
            result_key="metadata",
            timeout=timeout,
            credit_note_id=credit_note_id,
        )

    def patch_metadata(
        self,
        credit_note_id: str,
        input_object: Optional[Mapping[str, Optional[str]]] = None,
        timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT,
    ) -> Optional[Dict[str, Any]]:
        """PATCH /credit_notes/{credit_note_id}/metadata."""
        return self._request(
            "PATCH",
            "/credit_notes/{credit_note_id}/metadata",
            models.Metadata,
            input_object=input_object,
            body_root="metadata",
            result_key="metadata",
            timeout=timeout,
            credit_note_id=credit_note_id,
        )

    def destroy_metadata(
        self, credit_note_id: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> Optional[Dict[str, Any]]:
        """DELETE /credit_notes/{credit_note_id}/metadata."""
        return self._request(
            "DELETE",
            "/credit_notes/{credit_note_id}/metadata",
            models.Metadata,
            result_key="metadata",
            timeout=timeout,
            credit_note_id=credit_note_id,
        )

    def destroy_metadata_key(
        self, credit_note_id: str, key: str, timeout: Optional[httpx.Timeout] = DEFAULT_TIMEOUT
    ) -> Optional[Dict[str, Any]]:
        """DELETE /credit_notes/{credit_note_id}/metadata/{key}."""
        return self._request(
            "DELETE",
            "/credit_notes/{credit_note_id}/metadata/{key}",
            models.Metadata,
            result_key="metadata",
            timeout=timeout,
            credit_note_id=credit_note_id,
            key=key,
        )
