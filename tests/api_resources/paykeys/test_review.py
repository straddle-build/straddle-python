# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestReview:
    @smoke_case(
        "paykeys.review.setVerificationDecision:required",
        operation="setVerificationDecision",
        path="/v1/paykeys/{id}/review",
    )
    def test_method_set_verification_decision(self) -> None:
        review = client.paykeys.review.set_verification_decision(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            status="active",
        )

    @smoke_case(
        "paykeys.review.setVerificationDecision:all",
        operation="setVerificationDecision",
        path="/v1/paykeys/{id}/review",
    )
    def test_method_set_verification_decision_with_all_params(self) -> None:
        review = client.paykeys.review.set_verification_decision(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            status="active",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("paykeys.review.list:required", operation="list", path="/v1/paykeys/{id}/review")
    def test_method_list(self) -> None:
        review = client.paykeys.review.list(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("paykeys.review.list:all", operation="list", path="/v1/paykeys/{id}/review")
    def test_method_list_with_all_params(self) -> None:
        review = client.paykeys.review.list(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )
