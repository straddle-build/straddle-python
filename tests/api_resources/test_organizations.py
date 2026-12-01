# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestOrganizations:
    @smoke_case("organizations.create:required", operation="create", path="/v1/organizations")
    def test_method_create(self) -> None:
        organization = client.organizations.create(
            name="",
        )

    @smoke_case("organizations.create:all", operation="create", path="/v1/organizations")
    def test_method_create_with_all_params(self) -> None:
        organization = client.organizations.create(
            name="",
            metadata={},
            external_id="",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("organizations.list:required", operation="list", path="/v1/organizations")
    def test_method_list(self) -> None:
        organizations = client.organizations.list(
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
        )

    @smoke_case("organizations.list:all", operation="list", path="/v1/organizations")
    def test_method_list_with_all_params(self) -> None:
        organizations = client.organizations.list(
            name="name",
            external_id="external_id",
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("organizations.retrieve:required", operation="retrieve", path="/v1/organizations/{organization_id}")
    def test_method_retrieve(self) -> None:
        organization = client.organizations.retrieve(
            organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("organizations.retrieve:all", operation="retrieve", path="/v1/organizations/{organization_id}")
    def test_method_retrieve_with_all_params(self) -> None:
        organization = client.organizations.retrieve(
            organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )
