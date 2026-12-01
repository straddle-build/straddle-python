# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestBridge:
    @smoke_case(
        "bridge.createBankAccountPaykey:required", operation="createBankAccountPaykey", path="/v1/bridge/bank_account"
    )
    def test_method_create_bank_account_paykey(self) -> None:
        bridge = client.bridge.create_bank_account_paykey(
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            routing_number="xxxxxxxxx",
            account_number="",
            account_type="checking",
        )

    @smoke_case(
        "bridge.createBankAccountPaykey:all", operation="createBankAccountPaykey", path="/v1/bridge/bank_account"
    )
    def test_method_create_bank_account_paykey_with_all_params(self) -> None:
        bridge = client.bridge.create_bank_account_paykey(
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            routing_number="xxxxxxxxx",
            account_number="",
            account_type="checking",
            metadata={},
            config={"sandbox_outcome": "standard", "processing_method": "inline"},
            external_id="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("bridge.createPlaidPaykey:required", operation="createPlaidPaykey", path="/v1/bridge/plaid")
    def test_method_create_plaid_paykey(self) -> None:
        bridge = client.bridge.create_plaid_paykey(
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            plaid_token="",
        )

    @smoke_case("bridge.createPlaidPaykey:all", operation="createPlaidPaykey", path="/v1/bridge/plaid")
    def test_method_create_plaid_paykey_with_all_params(self) -> None:
        bridge = client.bridge.create_plaid_paykey(
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            plaid_token="",
            metadata={},
            config={"sandbox_outcome": "standard", "processing_method": "inline"},
            external_id="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("bridge.createToken:required", operation="createToken", path="/v1/bridge/initialize")
    def test_method_create_token(self) -> None:
        bridge = client.bridge.create_token(
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("bridge.createToken:all", operation="createToken", path="/v1/bridge/initialize")
    def test_method_create_token_with_all_params(self) -> None:
        bridge = client.bridge.create_token(
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            config={"sandbox_outcome": "standard", "processing_method": "inline"},
            external_id="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )

    @smoke_case("bridge.createQuilttPaykey:required", operation="createQuilttPaykey", path="/v1/bridge/quiltt")
    def test_method_create_quiltt_paykey(self) -> None:
        bridge = client.bridge.create_quiltt_paykey(
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            quiltt_token="",
        )

    @smoke_case("bridge.createQuilttPaykey:all", operation="createQuilttPaykey", path="/v1/bridge/quiltt")
    def test_method_create_quiltt_paykey_with_all_params(self) -> None:
        bridge = client.bridge.create_quiltt_paykey(
            customer_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            quiltt_token="",
            metadata={},
            config={"sandbox_outcome": "standard", "processing_method": "inline"},
            external_id="",
            straddle_account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
            idempotency_key="idempotency_key",
        )
