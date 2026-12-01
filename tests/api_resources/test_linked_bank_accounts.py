# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestLinkedBankAccounts:
    @smoke_case("linkedBankAccounts.create:required", operation="create", path="/v1/linked_bank_accounts")
    def test_method_create(self) -> None:
        linked_bank_account = client.linked_bank_accounts.create(
            bank_account={"account_holder": "", "routing_number": "xxxxxxxxx", "account_number": ""},
        )

    @smoke_case("linkedBankAccounts.create:all", operation="create", path="/v1/linked_bank_accounts")
    def test_method_create_with_all_params(self) -> None:
        linked_bank_account = client.linked_bank_accounts.create(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            bank_account={"account_holder": "", "routing_number": "xxxxxxxxx", "account_number": ""},
            metadata={},
            platform_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            purposes=["charges"],
            description="",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("linkedBankAccounts.list:required", operation="list", path="/v1/linked_bank_accounts")
    def test_method_list(self) -> None:
        linked_bank_accounts = client.linked_bank_accounts.list(
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
        )

    @smoke_case("linkedBankAccounts.list:all", operation="list", path="/v1/linked_bank_accounts")
    def test_method_list_with_all_params(self) -> None:
        linked_bank_accounts = client.linked_bank_accounts.list(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            page_number=1,
            page_size=100,
            sort_by="id",
            sort_order="asc",
            level="account",
            purpose="charges",
            status="created",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case(
        "linkedBankAccounts.update:required",
        operation="update",
        path="/v1/linked_bank_accounts/{linked_bank_account_id}",
    )
    def test_method_update(self) -> None:
        linked_bank_account = client.linked_bank_accounts.update(
            linked_bank_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            bank_account={"account_holder": "", "routing_number": "xxxxxxxxx", "account_number": ""},
        )

    @smoke_case(
        "linkedBankAccounts.update:all", operation="update", path="/v1/linked_bank_accounts/{linked_bank_account_id}"
    )
    def test_method_update_with_all_params(self) -> None:
        linked_bank_account = client.linked_bank_accounts.update(
            linked_bank_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            bank_account={"account_holder": "", "routing_number": "xxxxxxxxx", "account_number": ""},
            metadata={},
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case(
        "linkedBankAccounts.retrieve:required",
        operation="retrieve",
        path="/v1/linked_bank_accounts/{linked_bank_account_id}",
    )
    def test_method_retrieve(self) -> None:
        linked_bank_account = client.linked_bank_accounts.retrieve(
            linked_bank_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case(
        "linkedBankAccounts.retrieve:all",
        operation="retrieve",
        path="/v1/linked_bank_accounts/{linked_bank_account_id}",
    )
    def test_method_retrieve_with_all_params(self) -> None:
        linked_bank_account = client.linked_bank_accounts.retrieve(
            linked_bank_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case(
        "linkedBankAccounts.listUnmasked:required",
        operation="listUnmasked",
        path="/v1/linked_bank_accounts/{linked_bank_account_id}/unmask",
    )
    def test_method_list_unmasked(self) -> None:
        linked_bank_account = client.linked_bank_accounts.list_unmasked(
            linked_bank_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case(
        "linkedBankAccounts.listUnmasked:all",
        operation="listUnmasked",
        path="/v1/linked_bank_accounts/{linked_bank_account_id}/unmask",
    )
    def test_method_list_unmasked_with_all_params(self) -> None:
        linked_bank_account = client.linked_bank_accounts.list_unmasked(
            linked_bank_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )

    @smoke_case(
        "linkedBankAccounts.cancel:required",
        operation="cancel",
        path="/v1/linked_bank_accounts/{linked_bank_account_id}/cancel",
    )
    def test_method_cancel(self) -> None:
        linked_bank_account = client.linked_bank_accounts.cancel(
            linked_bank_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case(
        "linkedBankAccounts.cancel:all",
        operation="cancel",
        path="/v1/linked_bank_accounts/{linked_bank_account_id}/cancel",
    )
    def test_method_cancel_with_all_params(self) -> None:
        linked_bank_account = client.linked_bank_accounts.cancel(
            linked_bank_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )
