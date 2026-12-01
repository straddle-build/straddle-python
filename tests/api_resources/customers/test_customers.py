# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestCustomers:
    @smoke_case("customers.retrieve:required", operation="retrieve", path="/v1/customers/{id}")
    def test_method_retrieve(self) -> None:
        customer = client.customers.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("customers.retrieve:all", operation="retrieve", path="/v1/customers/{id}")
    def test_method_retrieve_with_all_params(self) -> None:
        customer = client.customers.retrieve(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("customers.update:required", operation="update", path="/v1/customers/{id}")
    def test_method_update(self) -> None:
        customer = client.customers.update(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            name="",
            email="user@example.com",
            phone="",
            device={"ip_address": "192.168.1.1"},
            status="verified",
        )

    @smoke_case("customers.update:all", operation="update", path="/v1/customers/{id}")
    def test_method_update_with_all_params(self) -> None:
        customer = client.customers.update(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            name="",
            email="user@example.com",
            address={"address1": "123 Main St", "address2": "Apt 1", "city": "Anytown", "state": "CA", "zip": "12345"},
            phone="",
            compliance_profile={"ssn": "123-45-6789", "dob": "1969-04-20"},
            external_id="",
            device={"ip_address": "192.168.1.1"},
            status="verified",
            metadata={},
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("customers.delete:required", operation="delete", path="/v1/customers/{id}")
    def test_method_delete(self) -> None:
        customer = client.customers.delete(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("customers.delete:all", operation="delete", path="/v1/customers/{id}")
    def test_method_delete_with_all_params(self) -> None:
        customer = client.customers.delete(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("customers.list:required", operation="list", path="/v1/customers")
    def test_method_list(self) -> None:
        customer_summaries = client.customers.list(
            page_number=1,
            page_size=100,
            sort_order="asc",
        )

    @smoke_case("customers.list:all", operation="list", path="/v1/customers")
    def test_method_list_with_all_params(self) -> None:
        customer_summaries = client.customers.list(
            page_number=1,
            page_size=100,
            sort_by="name",
            sort_order="asc",
            created_from="2024-01-01T00:00:00.000Z",
            created_to="2024-01-01T00:00:00.000Z",
            name="name",
            external_id="external_id",
            email="email",
            status=["pending"],
            search_text="search_text",
            types=["individual"],
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("customers.create:required", operation="create", path="/v1/customers")
    def test_method_create(self) -> None:
        customer = client.customers.create(
            name="Ron Swanson",
            type="individual",
            email="ron.swanson@pawnee.com",
            phone="+12128675309",
            device={"ip_address": "192.168.1.1"},
        )

    @smoke_case("customers.create:all", operation="create", path="/v1/customers")
    def test_method_create_with_all_params(self) -> None:
        customer = client.customers.create(
            name="Ron Swanson",
            type="individual",
            email="ron.swanson@pawnee.com",
            address={"address1": "123 Main St", "address2": "Apt 1", "city": "Anytown", "state": "CA", "zip": "12345"},
            phone="+12128675309",
            compliance_profile={"ssn": "123-45-6789", "dob": "1969-04-20"},
            external_id="customer_123",
            device={"ip_address": "192.168.1.1"},
            metadata={},
            config={"sandbox_outcome": "standard", "processing_method": "inline"},
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("customers.listUnmasked:required", operation="listUnmasked", path="/v1/customers/{id}/unmasked")
    def test_method_list_unmasked(self) -> None:
        customer = client.customers.list_unmasked(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("customers.listUnmasked:all", operation="listUnmasked", path="/v1/customers/{id}/unmasked")
    def test_method_list_unmasked_with_all_params(self) -> None:
        customer = client.customers.list_unmasked(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("customers.refreshReview:required", operation="refreshReview", path="/v1/customers/{id}/refresh_review")
    def test_method_refresh_review(self) -> None:
        customer = client.customers.refresh_review(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("customers.refreshReview:all", operation="refreshReview", path="/v1/customers/{id}/refresh_review")
    def test_method_refresh_review_with_all_params(self) -> None:
        customer = client.customers.refresh_review(
            id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )
