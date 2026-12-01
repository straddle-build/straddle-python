# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestPayments:
    @smoke_case("payments.list:required", operation="list", path="/v1/payments")
    def test_method_list(self) -> None:
        payment_summaries = client.payments.list(
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
            default_sort="id",
            default_sort_order="asc",
        )

    @smoke_case("payments.list:all", operation="list", path="/v1/payments")
    def test_method_list_with_all_params(self) -> None:
        payment_summaries = client.payments.list(
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
            payment_type=["charge"],
            payment_status=["created"],
            payment_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            external_id="external_id",
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            paykey_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            paykey="paykey",
            min_amount=1,
            max_amount=1,
            min_payment_date="2024-01-01",
            max_payment_date="2024-01-01",
            min_created_at="2024-01-01T00:00:00.000Z",
            max_created_at="2024-01-01T00:00:00.000Z",
            min_effective_at="2024-01-01T00:00:00.000Z",
            max_effective_at="2024-01-01T00:00:00.000Z",
            funding_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            search_text="search_text",
            default_page_size=1,
            default_sort="id",
            default_sort_order="asc",
            status_reason=["insufficient_funds"],
            status_source=["watchtower"],
            include_metadata=True,
            is_refund=True,
            has_refund=True,
            is_resubmit=True,
            has_resubmit=True,
            min_updated_at="2024-01-01T00:00:00.000Z",
            max_updated_at="2024-01-01T00:00:00.000Z",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )
