# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestRepresentatives:
    @smoke_case("representatives.create:required", operation="create", path="/v1/representatives")
    def test_method_create(self) -> None:
        representative = client.representatives.create(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            first_name="",
            last_name="",
            dob="1980-01-01",
            ssn_last4="1234",
            email="ron.swanson@pawnee.com",
            mobile_number="+12128675309",
            relationship={"primary": False, "control": False, "owner": False},
        )

    @smoke_case("representatives.create:all", operation="create", path="/v1/representatives")
    def test_method_create_with_all_params(self) -> None:
        representative = client.representatives.create(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            first_name="",
            last_name="",
            dob="1980-01-01",
            ssn_last4="1234",
            email="ron.swanson@pawnee.com",
            mobile_number="+12128675309",
            relationship={"primary": False, "control": False, "owner": False, "percent_ownership": 0, "title": ""},
            external_id="",
            metadata={},
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("representatives.list:required", operation="list", path="/v1/representatives")
    def test_method_list(self) -> None:
        representatives = client.representatives.list(
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
        )

    @smoke_case("representatives.list:all", operation="list", path="/v1/representatives")
    def test_method_list_with_all_params(self) -> None:
        representatives = client.representatives.list(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
            platform_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            level="account",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("representatives.update:required", operation="update", path="/v1/representatives/{representative_id}")
    def test_method_update(self) -> None:
        representative = client.representatives.update(
            representative_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            first_name="Ron",
            last_name="Swanson",
            dob="1980-01-01",
            ssn_last4="1234",
            email="ron.swanson@pawnee.com",
            mobile_number="+12128675309",
            relationship={"primary": False, "control": False, "owner": False},
        )

    @smoke_case("representatives.update:all", operation="update", path="/v1/representatives/{representative_id}")
    def test_method_update_with_all_params(self) -> None:
        representative = client.representatives.update(
            representative_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            first_name="Ron",
            last_name="Swanson",
            dob="1980-01-01",
            ssn_last4="1234",
            email="ron.swanson@pawnee.com",
            mobile_number="+12128675309",
            relationship={"primary": False, "control": False, "owner": False, "percent_ownership": 0, "title": ""},
            external_id="",
            metadata={},
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case(
        "representatives.retrieve:required", operation="retrieve", path="/v1/representatives/{representative_id}"
    )
    def test_method_retrieve(self) -> None:
        representative = client.representatives.retrieve(
            representative_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("representatives.retrieve:all", operation="retrieve", path="/v1/representatives/{representative_id}")
    def test_method_retrieve_with_all_params(self) -> None:
        representative = client.representatives.retrieve(
            representative_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case(
        "representatives.listUnmasked:required",
        operation="listUnmasked",
        path="/v1/representatives/{representative_id}/unmask",
    )
    def test_method_list_unmasked(self) -> None:
        representative = client.representatives.list_unmasked(
            representative_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case(
        "representatives.listUnmasked:all",
        operation="listUnmasked",
        path="/v1/representatives/{representative_id}/unmask",
    )
    def test_method_list_unmasked_with_all_params(self) -> None:
        representative = client.representatives.list_unmasked(
            representative_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )
