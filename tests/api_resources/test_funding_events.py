# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestFundingEvents:
    @smoke_case("fundingEvents.list:required", operation="list", path="/v1/funding_events")
    def test_method_list(self) -> None:
        funding_event_summaries = client.funding_events.list(
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
        )

    @smoke_case("fundingEvents.list:all", operation="list", path="/v1/funding_events")
    def test_method_list_with_all_params(self) -> None:
        funding_event_summaries = client.funding_events.list(
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
            created_from="2024-01-01",
            created_to="2024-01-01",
            direction="deposit",
            event_type="charge_deposit",
            trace_number="trace_number",
            search_text="search_text",
            status=["created"],
            trace_id="trace_id",
            status_reason=["insufficient_funds"],
            status_source=["watchtower"],
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("fundingEvents.retrieve:required", operation="retrieve", path="/v1/funding_events/{id}")
    def test_method_retrieve(self) -> None:
        funding_event = client.funding_events.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("fundingEvents.retrieve:all", operation="retrieve", path="/v1/funding_events/{id}")
    def test_method_retrieve_with_all_params(self) -> None:
        funding_event = client.funding_events.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("fundingEvents.simulate:required", operation="simulate", path="/v1/funding_events/simulate")
    def test_method_simulate(self) -> None:
        funding_event = client.funding_events.simulate(
            funding_event_job_type="charges",
        )

    @smoke_case("fundingEvents.simulate:all", operation="simulate", path="/v1/funding_events/simulate")
    def test_method_simulate_with_all_params(self) -> None:
        funding_event = client.funding_events.simulate(
            funding_event_job_type="charges",
            sandbox_outcome="standard",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("fundingEvents.listPayments:required", operation="listPayments", path="/v1/funding_event_payments/{id}")
    def test_method_list_payments(self) -> None:
        funding_event_payments = client.funding_events.list_payments(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            default_sort_order="asc",
            sort_order="asc",
        )

    @smoke_case("fundingEvents.listPayments:all", operation="listPayments", path="/v1/funding_event_payments/{id}")
    def test_method_list_payments_with_all_params(self) -> None:
        funding_event_payments = client.funding_events.list_payments(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            page_number=1,
            page_size=1,
            include_metadata=True,
            default_page_size=1,
            default_sort="created_at",
            default_sort_order="asc",
            sort_by="created_at",
            sort_order="asc",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )
