# Change Log

## [1.0.0b0](https://github.com/auth0/teams-python/tree/1.0.0b0) (2026-12-14)

**BETA RELEASE** - This is the first beta release of the Python SDK for the Auth0 Teams API, built for the Limited EA. Minor API adjustments may occur before the final 1.0.0 release.

**Added**

- **Tenants** - list, create, get and delete tenants with `client.tenants`.
- **Members** - list and get team members with `client.members`, plus the nested `tenants.members` and `members.tenants` clients.
- **Environments** - list the environment identifiers where your tenants live with `client.environments`. These identifiers are for use with `members.tenants.list`.
- **Token authentication** - pass a static token string, or a callable that returns one from your own auth flow. A `token` that is `None`, empty, or any other type raises `ValueError` at construction.
- **Sync and async** - use `Teams` or `AsyncTeams`.
- **Teams API v1** - all requests go through the `/api/v1` prefix. The base URL defaults to `https://{team_slug}.teams.auth0.com`.
- **Input validation** - `team_slug` must be a single DNS label when the base URL is derived from it, otherwise `ValueError` is raised. A custom `base_url` is limited to loopback hosts and non-production domains.
- **Typed models** - `TenantNamePrefix`, `HostEnvironment`, `TeamMemberRoleResponseEnum`, `ErrorResponse` and a typed `ServiceUnavailableError`.
- **Pagination and raw responses** - list methods return a `SyncPager` or `AsyncPager`, with the typed response on `.response`. `.with_raw_response` gives access to headers, the status code and the typed body on non-paginated calls such as `members.get` and `environments.list`.
- **Resilience and customization** - automatic retries with exponential backoff, client and per-request timeouts, additional headers, opt-in debug logging that redacts sensitive headers (set `silent` to `False` in the `logging` option to enable it), the `client_info` telemetry option, and a custom `httpx` client.

**Note**

- Client credentials are not supported in this EA release. `token` is required.
- Requires Python 3.11 or later. Install with `pip install auth0-teams-python==1.0.0b0`.
- See the [README](https://github.com/auth0/teams-python#readme) for setup and usage, and the [API reference](https://github.com/auth0/teams-python/blob/main/reference.md) for every method.
