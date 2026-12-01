# File generated from our OpenAPI spec by Scalar. See README.md for details.

# Smoke tests for one part of the client; see tests/smoke_support.py for how to run them.
from __future__ import annotations

from tests.smoke_support import client, smoke_case


class TestAccountSettings:
    @smoke_case("accountSettings.retrieve:required", operation="retrieve", path="/v1/account_settings/{account_id}")
    def test_method_retrieve(self) -> None:
        account_setting = client.account_settings.retrieve(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
        )

    @smoke_case("accountSettings.retrieve:all", operation="retrieve", path="/v1/account_settings/{account_id}")
    def test_method_retrieve_with_all_params(self) -> None:
        account_setting = client.account_settings.retrieve(
            account_id="7c9e6679-7425-40de-944b-e07fc1f90ae7",
            request_id="request_id",
            correlation_id="correlation_id",
        )
