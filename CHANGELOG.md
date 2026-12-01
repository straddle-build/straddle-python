# Changelog

## [1.1.1](https://github.com/straddle-build/straddle-python/compare/v1.1.0...v1.1.1) (2026-12-01)


### Bug Fixes

* preserve PyPI Repository Project-URL (ME-806) alongside Scalar native urls ([e2afd7c](https://github.com/straddle-build/straddle-python/commit/e2afd7cc25882f7a4de006a27e7a173ffbf52ae7))


### Chores

* **api:** update generated SDK content ([2555cb4](https://github.com/straddle-build/straddle-python/commit/2555cb4a5c76b5cb648921f2424171222662cdef))
* **api:** update generated SDK content ([d28c881](https://github.com/straddle-build/straddle-python/commit/d28c8815070c0f1005d3941e4eaab93ca2050791))
* **api:** update generated SDK content ([98ed3db](https://github.com/straddle-build/straddle-python/commit/98ed3db17e3b11d22f39ac5b37f060c681c3d3e8))
* use Scalar native [project.urls] metadata in pyproject.toml ([a871911](https://github.com/straddle-build/straddle-python/commit/a8719111b8455145824822c49cb9ea63082f26db))


### Documentation

* hand README.md ownership to Scalar readme.sections config ([ed82cf3](https://github.com/straddle-build/straddle-python/commit/ed82cf37b5247b6b45cc677b8a452d2c43de4e7a))

## [1.1.0](https://github.com/straddle-build/straddle-python/compare/v1.0.5...v1.1.0) (2026-12-01)


### ⚠ BREAKING CHANGES

* **api:** 6 breaking changes to the SDK surface.
    - request-shape `POST v1/accounts/{p}/capability_requests.charges.max_amount` — wire-compatible primitives differ (int vs float) (review: direction-dependent; read the hunk)
    - request-shape `POST v1/accounts/{p}/capability_requests.charges.daily_amount` — wire-compatible primitives differ (int vs float) (review: direction-dependent; read the hunk)
    - request-shape `POST v1/accounts/{p}/capability_requests.charges.monthly_amount` — wire-compatible primitives differ (int vs float) (review: direction-dependent; read the hunk)
    - request-shape `POST v1/accounts/{p}/capability_requests.payouts.max_amount` — wire-compatible primitives differ (int vs float) (review: direction-dependent; read the hunk)
    - request-shape `POST v1/accounts/{p}/capability_requests.payouts.daily_amount` — wire-compatible primitives differ (int vs float) (review: direction-dependent; read the hunk)
    - request-shape `POST v1/accounts/{p}/capability_requests.payouts.monthly_amount` — wire-compatible primitives differ (int vs float) (review: direction-dependent; read the hunk)

### Features

* **api:** update SDK surface (8 changes) ([47560ee](https://github.com/straddle-build/straddle-python/commit/47560ee0e549cf6be7d47b70abe7bde41ccaa69c))


### Chores

* release 1.1.0 ([99854dc](https://github.com/straddle-build/straddle-python/commit/99854dcd7388fc239d4a23b4cc4d1ca1c3ebf016))
* temporarily align conflicting files for Scalar 0.47.0 / API 1.0.6 regeneration ([45d7c08](https://github.com/straddle-build/straddle-python/commit/45d7c089eef36a3052b329ff7d1778e9c8eabe04))


### Documentation

* refresh Python SDK quickstart and examples ([#6](https://github.com/straddle-build/straddle-python/issues/6)) ([72cbf88](https://github.com/straddle-build/straddle-python/commit/72cbf885e9199e5acd942c54ce76843da2864dfa))
* restore Python README quickstart and PyPI Repository URL (ME-806) after 1.0.6 sync ([9dec40c](https://github.com/straddle-build/straddle-python/commit/9dec40c760498a3c5231930699069f1638385eeb))

## [1.0.5](https://github.com/straddle-build/straddle-python/compare/v1.0.4...v1.0.5) (2026-09-27)


### Bug Fixes

* add repository URL to package metadata ([16f30d7](https://github.com/straddle-build/straddle-python/commit/16f30d7ce6f2c06e4b115d3fcdacf276a9249474))

## [1.0.4](https://github.com/straddle-build/straddle-python/compare/v1.0.0...v1.0.4) (2026-09-13)


### ⚠ BREAKING CHANGES

* **api:** 16 breaking changes to the SDK surface.
    - Response content type of `bridge.createBankAccountPaykey` changed from `text/plain` to `application/json`.
    - `400` error response of `bridge.createBankAccountPaykey` changed from `error_response` to `error_response`.
    - Response content type of `customers.create` changed from `text/plain` to `application/json`.
    - `400` error response of `customers.create` changed from `error_response` to `error_response`.
    - Response content type of `charges.create` changed from `text/plain` to `application/json`.
    - `400` error response of `charges.create` changed from `error_response` to `error_response`.
    - Response content type of `payouts.create` changed from `text/plain` to `application/json`.
    - `400` error response of `payouts.create` changed from `error_response` to `error_response`.
    - Property `payout.created_at` is now required.
    - Property `payout.created_at` type changed from `string<date-time> | null` to `string<date-time>`.
    - Property `payout.updated_at` is now required.
    - Property `payout.updated_at` type changed from `string<date-time> | null` to `string<date-time>`.
    - Property `unmasked_payout.created_at` is now required.
    - Property `unmasked_payout.created_at` type changed from `string<date-time> | null` to `string<date-time>`.
    - Property `unmasked_payout.updated_at` is now required.
    - Property `unmasked_payout.updated_at` type changed from `string<date-time> | null` to `string<date-time>`.
* **api:** 4 breaking changes to the SDK surface.
    - Property `embed_error_response.data` type changed from `unknown | null` to `unknown`.
    - Schema `customer_address` shape changed.
    - Schema `unmasked_compliance_profile` shape changed.
    - Schema `compliance_profile` shape changed.

### Features

* **api:** update property embed_error_response.data (+3 more changes) ([e66d4b9](https://github.com/straddle-build/straddle-python/commit/e66d4b94c45713b4d6037976fbb77dd0faa9f758))
* **api:** update SDK surface (17 changes) ([0a4bf62](https://github.com/straddle-build/straddle-python/commit/0a4bf62e68a0979478667fd2c9ddf9903ab33a67))


### Chores

* **api:** regenerate SDK ([6d9023f](https://github.com/straddle-build/straddle-python/commit/6d9023f8cb00ae387c2c759dea915fb1f314dc18))
* release 1.0.4 ([d019d90](https://github.com/straddle-build/straddle-python/commit/d019d9030d3e657f6582971ca309806d10d53f11))
* release 1.0.4 ([5f16e1d](https://github.com/straddle-build/straddle-python/commit/5f16e1d6a9f4b2aa1aff78919a6a0eeecba3c8e4))

## [1.0.0](https://github.com/straddle-build/straddle-python/compare/v0.1.0...v1.0.0) (2026-09-03)


### Features

* **api:** initial SDK generation ([baec056](https://github.com/straddle-build/straddle-python/commit/baec056eb5e576ee2d382891e27609ee73eddb34))


### Chores

* **api:** update generated SDK content ([f84daa4](https://github.com/straddle-build/straddle-python/commit/f84daa48f8ec27e8e5ab914486e18f7dc2e8b106))
* release 1.0.0 ([fd0bf55](https://github.com/straddle-build/straddle-python/commit/fd0bf556b2df7abea436726487a30b9348a1ddf5))
* release 1.0.0 ([bd5c1ca](https://github.com/straddle-build/straddle-python/commit/bd5c1ca9c6c1c1437ef63c2c10d2db9cc99509e6))
