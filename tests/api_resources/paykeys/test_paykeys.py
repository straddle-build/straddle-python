# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestPaykeys:
    @smoke_case("paykeys.retrieve:required", operation="retrieve", path="/v1/paykeys/{id}")
    def test_method_retrieve(self) -> None:
        paykey = client.paykeys.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("paykeys.retrieve:all", operation="retrieve", path="/v1/paykeys/{id}")
    def test_method_retrieve_with_all_params(self) -> None:
        paykey = client.paykeys.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("paykeys.listUnmasked:required", operation="listUnmasked", path="/v1/paykeys/{id}/unmasked")
    def test_method_list_unmasked(self) -> None:
        paykey = client.paykeys.list_unmasked(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("paykeys.listUnmasked:all", operation="listUnmasked", path="/v1/paykeys/{id}/unmasked")
    def test_method_list_unmasked_with_all_params(self) -> None:
        paykey = client.paykeys.list_unmasked(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("paykeys.list:required", operation="list", path="/v1/paykeys")
    def test_method_list(self) -> None:
        paykey_summaries = client.paykeys.list(
            page_number=1,
            page_size=100,
            sort_order="asc",
        )

    @smoke_case("paykeys.list:all", operation="list", path="/v1/paykeys")
    def test_method_list_with_all_params(self) -> None:
        paykey_summaries = client.paykeys.list(
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            page_number=1,
            page_size=100,
            status=["pending"],
            sort_by="institution_name",
            sort_order="asc",
            source=["bank_account"],
            unblock_eligible=True,
            search_text="search_text",
            created_from="2024-01-01T00:00:00.000Z",
            created_to="2024-01-01T00:00:00.000Z",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("paykeys.reveal:required", operation="reveal", path="/v1/paykeys/{id}/reveal")
    def test_method_reveal(self) -> None:
        paykey = client.paykeys.reveal(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("paykeys.reveal:all", operation="reveal", path="/v1/paykeys/{id}/reveal")
    def test_method_reveal_with_all_params(self) -> None:
        paykey = client.paykeys.reveal(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("paykeys.cancel:required", operation="cancel", path="/v1/paykeys/{id}/cancel")
    def test_method_cancel(self) -> None:
        paykey = client.paykeys.cancel(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("paykeys.cancel:all", operation="cancel", path="/v1/paykeys/{id}/cancel")
    def test_method_cancel_with_all_params(self) -> None:
        paykey = client.paykeys.cancel(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            reason="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("paykeys.refreshReview:required", operation="refreshReview", path="/v1/paykeys/{id}/refresh_review")
    def test_method_refresh_review(self) -> None:
        paykey = client.paykeys.refresh_review(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("paykeys.refreshReview:all", operation="refreshReview", path="/v1/paykeys/{id}/refresh_review")
    def test_method_refresh_review_with_all_params(self) -> None:
        paykey = client.paykeys.refresh_review(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("paykeys.refreshBalance:required", operation="refreshBalance", path="/v1/paykeys/{id}/refresh_balance")
    def test_method_refresh_balance(self) -> None:
        paykey = client.paykeys.refresh_balance(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("paykeys.refreshBalance:all", operation="refreshBalance", path="/v1/paykeys/{id}/refresh_balance")
    def test_method_refresh_balance_with_all_params(self) -> None:
        paykey = client.paykeys.refresh_balance(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("paykeys.unblock:required", operation="unblock", path="/v1/paykeys/{id}/unblock")
    def test_method_unblock(self) -> None:
        paykey = client.paykeys.unblock(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("paykeys.unblock:all", operation="unblock", path="/v1/paykeys/{id}/unblock")
    def test_method_unblock_with_all_params(self) -> None:
        paykey = client.paykeys.unblock(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            message="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )
