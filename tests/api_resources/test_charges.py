# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestCharges:
    @smoke_case("charges.retrieve:required", operation="retrieve", path="/v1/charges/{id}")
    def test_method_retrieve(self) -> None:
        charge = client.charges.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("charges.retrieve:all", operation="retrieve", path="/v1/charges/{id}")
    def test_method_retrieve_with_all_params(self) -> None:
        charge = client.charges.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("charges.update:required", operation="update", path="/v1/charges/{id}")
    def test_method_update(self) -> None:
        charge = client.charges.update(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            description="Monthly subscription fee",
            amount=10000,
            payment_date="2024-01-01",
        )

    @smoke_case("charges.update:all", operation="update", path="/v1/charges/{id}")
    def test_method_update_with_all_params(self) -> None:
        charge = client.charges.update(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            description="Monthly subscription fee",
            amount=10000,
            payment_date="2024-01-01",
            metadata={},
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("charges.create:required", operation="create", path="/v1/charges")
    def test_method_create(self) -> None:
        charge = client.charges.create(
            paykey="",
            description="Monthly subscription fee",
            amount=10000,
            currency="USD",
            payment_date="2024-01-01",
            consent_type="internet",
            device={"ip_address": "192.168.1.1"},
            external_id="",
            config={"balance_check": "enabled"},
        )

    @smoke_case("charges.create:all", operation="create", path="/v1/charges")
    def test_method_create_with_all_params(self) -> None:
        charge = client.charges.create(
            paykey="",
            description="Monthly subscription fee",
            amount=10000,
            currency="USD",
            payment_date="2024-01-01",
            consent_type="internet",
            device={"ip_address": "192.168.1.1"},
            external_id="",
            config={
                "balance_check": "enabled",
                "sandbox_outcome": "standard",
                "auto_hold": False,
                "auto_hold_message": "",
            },
            metadata={},
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("charges.hold:required", operation="hold", path="/v1/charges/{id}/hold")
    def test_method_hold(self) -> None:
        charge = client.charges.hold(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("charges.hold:all", operation="hold", path="/v1/charges/{id}/hold")
    def test_method_hold_with_all_params(self) -> None:
        charge = client.charges.hold(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            reason="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("charges.release:required", operation="release", path="/v1/charges/{id}/release")
    def test_method_release(self) -> None:
        charge = client.charges.release(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("charges.release:all", operation="release", path="/v1/charges/{id}/release")
    def test_method_release_with_all_params(self) -> None:
        charge = client.charges.release(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            reason="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("charges.cancel:required", operation="cancel", path="/v1/charges/{id}/cancel")
    def test_method_cancel(self) -> None:
        charge = client.charges.cancel(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("charges.cancel:all", operation="cancel", path="/v1/charges/{id}/cancel")
    def test_method_cancel_with_all_params(self) -> None:
        charge = client.charges.cancel(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            reason="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("charges.listUnmasked:required", operation="listUnmasked", path="/v1/charges/{id}/unmask")
    def test_method_list_unmasked(self) -> None:
        charge = client.charges.list_unmasked(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("charges.listUnmasked:all", operation="listUnmasked", path="/v1/charges/{id}/unmask")
    def test_method_list_unmasked_with_all_params(self) -> None:
        charge = client.charges.list_unmasked(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("charges.resubmit:required", operation="resubmit", path="/v1/charges/{id}/resubmit")
    def test_method_resubmit(self) -> None:
        charge = client.charges.resubmit(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("charges.resubmit:all", operation="resubmit", path="/v1/charges/{id}/resubmit")
    def test_method_resubmit_with_all_params(self) -> None:
        charge = client.charges.resubmit(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            description="",
            payment_date="2024-01-01",
            external_id="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("charges.refund:required", operation="refund", path="/v1/charges/{id}/refund")
    def test_method_refund(self) -> None:
        charge = client.charges.refund(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("charges.refund:all", operation="refund", path="/v1/charges/{id}/refund")
    def test_method_refund_with_all_params(self) -> None:
        charge = client.charges.refund(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            amount=5000,
            description="",
            external_id="",
            payment_date="2024-01-01",
            metadata={},
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case(
        "charges.uploadAuthorizationProof:required",
        operation="uploadAuthorizationProof",
        path="/v1/charges/{id}/authorization",
    )
    def test_method_upload_authorization_proof(self) -> None:
        charge = client.charges.upload_authorization_proof(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            file=b"file",
        )

    @smoke_case(
        "charges.uploadAuthorizationProof:all",
        operation="uploadAuthorizationProof",
        path="/v1/charges/{id}/authorization",
    )
    def test_method_upload_authorization_proof_with_all_params(self) -> None:
        charge = client.charges.upload_authorization_proof(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            file=b"file",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )
