# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestPayouts:
    @smoke_case("payouts.retrieve:required", operation="retrieve", path="/v1/payouts/{id}")
    def test_method_retrieve(self) -> None:
        payout = client.payouts.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("payouts.retrieve:all", operation="retrieve", path="/v1/payouts/{id}")
    def test_method_retrieve_with_all_params(self) -> None:
        payout = client.payouts.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("payouts.update:required", operation="update", path="/v1/payouts/{id}")
    def test_method_update(self) -> None:
        payout = client.payouts.update(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            description="",
            amount=10000,
            payment_date="2024-01-01",
        )

    @smoke_case("payouts.update:all", operation="update", path="/v1/payouts/{id}")
    def test_method_update_with_all_params(self) -> None:
        payout = client.payouts.update(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            description="",
            amount=10000,
            payment_date="2024-01-01",
            metadata={},
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("payouts.create:required", operation="create", path="/v1/payouts")
    def test_method_create(self) -> None:
        payout = client.payouts.create(
            paykey="",
            description="Vendor invoice payment",
            amount=10000,
            currency="USD",
            payment_date="2024-01-01",
            device={"ip_address": "192.168.1.1"},
            external_id="",
        )

    @smoke_case("payouts.create:all", operation="create", path="/v1/payouts")
    def test_method_create_with_all_params(self) -> None:
        payout = client.payouts.create(
            paykey="",
            description="Vendor invoice payment",
            amount=10000,
            currency="USD",
            payment_date="2024-01-01",
            device={"ip_address": "192.168.1.1"},
            external_id="",
            config={"sandbox_outcome": "standard", "auto_hold": False, "auto_hold_message": ""},
            metadata={},
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("payouts.hold:required", operation="hold", path="/v1/payouts/{id}/hold")
    def test_method_hold(self) -> None:
        payout = client.payouts.hold(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("payouts.hold:all", operation="hold", path="/v1/payouts/{id}/hold")
    def test_method_hold_with_all_params(self) -> None:
        payout = client.payouts.hold(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            reason="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("payouts.release:required", operation="release", path="/v1/payouts/{id}/release")
    def test_method_release(self) -> None:
        payout = client.payouts.release(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("payouts.release:all", operation="release", path="/v1/payouts/{id}/release")
    def test_method_release_with_all_params(self) -> None:
        payout = client.payouts.release(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            reason="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("payouts.cancel:required", operation="cancel", path="/v1/payouts/{id}/cancel")
    def test_method_cancel(self) -> None:
        payout = client.payouts.cancel(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("payouts.cancel:all", operation="cancel", path="/v1/payouts/{id}/cancel")
    def test_method_cancel_with_all_params(self) -> None:
        payout = client.payouts.cancel(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            reason="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("payouts.listUnmasked:required", operation="listUnmasked", path="/v1/payouts/{id}/unmask")
    def test_method_list_unmasked(self) -> None:
        payout = client.payouts.list_unmasked(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("payouts.listUnmasked:all", operation="listUnmasked", path="/v1/payouts/{id}/unmask")
    def test_method_list_unmasked_with_all_params(self) -> None:
        payout = client.payouts.list_unmasked(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("payouts.resubmit:required", operation="resubmit", path="/v1/payouts/{id}/resubmit")
    def test_method_resubmit(self) -> None:
        payout = client.payouts.resubmit(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("payouts.resubmit:all", operation="resubmit", path="/v1/payouts/{id}/resubmit")
    def test_method_resubmit_with_all_params(self) -> None:
        payout = client.payouts.resubmit(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            description="",
            payment_date="2024-01-01",
            external_id="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case(
        "payouts.uploadAuthorizationProof:required",
        operation="uploadAuthorizationProof",
        path="/v1/payouts/{id}/authorization",
    )
    def test_method_upload_authorization_proof(self) -> None:
        payout = client.payouts.upload_authorization_proof(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            file=b"file",
        )

    @smoke_case(
        "payouts.uploadAuthorizationProof:all",
        operation="uploadAuthorizationProof",
        path="/v1/payouts/{id}/authorization",
    )
    def test_method_upload_authorization_proof_with_all_params(self) -> None:
        payout = client.payouts.upload_authorization_proof(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            file=b"file",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )
