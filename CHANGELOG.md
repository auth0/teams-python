# Change Log

## [1.0.0b0](https://github.com/auth0/teams-python/tree/1.0.0b0) (2026-12-14)

**Added**
- feat: add the `Teams` and `AsyncTeams` clients for the Teams API v1. All requests use the `/api/v1` prefix and the base URL is derived from `team_slug` as `https://{team_slug}.teams.auth0.com` [\#11](https://github.com/auth0/teams-python/pull/11) ([developerkunal](https://github.com/developerkunal))
- feat: add the `tenants` client with `list`, `create`, `get` and `delete`, and a nested `tenants.members` client with `list` [\#11](https://github.com/auth0/teams-python/pull/11) ([developerkunal](https://github.com/developerkunal))
- feat: add the `members` client with `list` and `get`, and a nested `members.tenants` client with `list` [\#11](https://github.com/auth0/teams-python/pull/11) ([developerkunal](https://github.com/developerkunal))
- feat: add the `environments` client with `list` [\#11](https://github.com/auth0/teams-python/pull/11) ([developerkunal](https://github.com/developerkunal))
- feat: add `ErrorResponse`, `HostEnvironment`, `TenantNamePrefix`, `ServiceUnavailableError` and `TeamMemberRoleResponseEnum` [\#11](https://github.com/auth0/teams-python/pull/11) ([developerkunal](https://github.com/developerkunal))
- feat: authenticate with a static `token` string or a callable that returns one. `token` is validated at construction and `None`, an empty string or any other type raises `ValueError`. `team_slug` must be a single DNS label when the base URL is derived from it, otherwise `ValueError` is raised [\#12](https://github.com/auth0/teams-python/pull/12) ([developerkunal](https://github.com/developerkunal))

**Changed**
- docs: update the README with a banner header, a Documentation section and a consolidated Getting Started section [\#7](https://github.com/auth0/teams-python/pull/7) ([rmad17](https://github.com/rmad17))
