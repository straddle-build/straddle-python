# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestAccounts:
    @smoke_case("accounts.retrieve:required", operation="retrieve", path="/v1/accounts/{account_id}")
    def test_method_retrieve(self) -> None:
        account = client.accounts.retrieve(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("accounts.retrieve:all", operation="retrieve", path="/v1/accounts/{account_id}")
    def test_method_retrieve_with_all_params(self) -> None:
        account = client.accounts.retrieve(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("accounts.update:required", operation="update", path="/v1/accounts/{account_id}")
    def test_method_update(self) -> None:
        account = client.accounts.update(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            business_profile={"name": "", "website": "https://example.com"},
        )

    @smoke_case("accounts.update:all", operation="update", path="/v1/accounts/{account_id}")
    def test_method_update_with_all_params(self) -> None:
        account = client.accounts.update(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            business_profile={
                "name": "",
                "website": "https://example.com",
                "legal_name": "",
                "description": "",
                "use_case": "",
                "tax_id": "",
                "phone": "",
                "address": {"line1": "", "city": "", "state": "", "postal_code": ""},
                "industry": {},
                "support_channels": {},
            },
            metadata={},
            external_id="",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("accounts.create:required", operation="create", path="/v1/accounts")
    def test_method_create(self) -> None:
        account = client.accounts.create(
            organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            account_type="business",
            business_profile={"name": "", "website": "https://example.com"},
            access_level="standard",
        )

    @smoke_case("accounts.create:all", operation="create", path="/v1/accounts")
    def test_method_create_with_all_params(self) -> None:
        account = client.accounts.create(
            organization_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            account_type="business",
            business_profile={
                "name": "",
                "website": "https://example.com",
                "legal_name": "",
                "description": "",
                "use_case": "",
                "tax_id": "",
                "phone": "",
                "address": {"line1": "", "city": "", "state": "", "postal_code": ""},
                "industry": {},
                "support_channels": {},
            },
            access_level="standard",
            metadata={},
            external_id="",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("accounts.list:required", operation="list", path="/v1/accounts")
    def test_method_list(self) -> None:
        accounts = client.accounts.list(
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
        )

    @smoke_case("accounts.list:all", operation="list", path="/v1/accounts")
    def test_method_list_with_all_params(self) -> None:
        accounts = client.accounts.list(
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
            search_text="search_text",
            status="created",
            type="business",
            external_id="external_id",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case("accounts.onboard:required", operation="onboard", path="/v1/accounts/{account_id}/onboard")
    def test_method_onboard(self) -> None:
        account = client.accounts.onboard(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            terms_of_service={
                "accepted_date": "2024-01-01T00:00:00.000Z",
                "agreement_url": "",
                "agreement_type": "embedded",
            },
        )

    @smoke_case("accounts.onboard:all", operation="onboard", path="/v1/accounts/{account_id}/onboard")
    def test_method_onboard_with_all_params(self) -> None:
        account = client.accounts.onboard(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            terms_of_service={
                "accepted_date": "2024-01-01T00:00:00.000Z",
                "accepted_ip": "",
                "accepted_user_agent": "",
                "agreement_url": "",
                "agreement_type": "embedded",
            },
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case(
        "accounts.simulateOnboarding:required",
        operation="simulateOnboarding",
        path="/v1/accounts/{account_id}/simulate",
    )
    def test_method_simulate_onboarding(self) -> None:
        account = client.accounts.simulate_onboarding(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case(
        "accounts.simulateOnboarding:all", operation="simulateOnboarding", path="/v1/accounts/{account_id}/simulate"
    )
    def test_method_simulate_onboarding_with_all_params(self) -> None:
        account = client.accounts.simulate_onboarding(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            final_status="onboarding",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )
