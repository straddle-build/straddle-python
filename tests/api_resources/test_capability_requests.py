# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestCapabilityRequests:
    @smoke_case(
        "capabilityRequests.create:required", operation="create", path="/v1/accounts/{account_id}/capability_requests"
    )
    def test_method_create(self) -> None:
        capability_requests = client.capability_requests.create(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case(
        "capabilityRequests.create:all", operation="create", path="/v1/accounts/{account_id}/capability_requests"
    )
    def test_method_create_with_all_params(self) -> None:
        capability_requests = client.capability_requests.create(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            charges={"enable": False, "max_amount": 0, "daily_amount": 0, "monthly_count": 0, "monthly_amount": 0},
            payouts={"enable": False, "max_amount": 0, "daily_amount": 0, "monthly_count": 0, "monthly_amount": 0},
            internet={"enable": False},
            individuals={"enable": False},
            businesses={"enable": False},
            signed_agreement={"enable": False},
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case(
        "capabilityRequests.list:required", operation="list", path="/v1/accounts/{account_id}/capability_requests"
    )
    def test_method_list(self) -> None:
        capability_requests = client.capability_requests.list(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
        )

    @smoke_case("capabilityRequests.list:all", operation="list", path="/v1/accounts/{account_id}/capability_requests")
    def test_method_list_with_all_params(self) -> None:
        capability_requests = client.capability_requests.list(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            type="charges",
            category="payment_type",
            status="active",
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
            request_id="request_id",
            correlation_id="correlation_id",
        )
