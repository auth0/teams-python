"""Wire tests that drive the public ``auth0.teams.Teams`` wrapper against WireMock.

The Fern-generated ``tests/wire`` suite exercises the raw generated client. This
module covers the integration surface real integrators use — the hand-authored
public wrapper — and checks the request each call sends.

Lives under ``tests/custom`` (fenced by ``.fernignore``) so it survives Fern
regenerations of ``tests/wire``.
"""

from .wire_support import build_public_client, verify_request_count


def test_members_list_routes_and_forwards_query_params() -> None:
    test_id = "custom.members.list.0"
    client = build_public_client(test_id)
    client.members.list(take=1, from_="from")
    verify_request_count(test_id, "GET", "/api/v1/members", {"take": "1", "from": "from"}, 1)


def test_tenants_delete_routes() -> None:
    test_id = "custom.tenants.delete.0"
    client = build_public_client(test_id)
    client.tenants.delete(tenant_id="538c9e21-e3d5-4ad6-b3d0-352c62369fb0")
    verify_request_count(test_id, "DELETE", "/api/v1/tenants/538c9e21-e3d5-4ad6-b3d0-352c62369fb0", None, 1)


def test_environments_list_routes() -> None:
    test_id = "custom.environments.list.0"
    client = build_public_client(test_id)
    client.environments.list()
    verify_request_count(test_id, "GET", "/api/v1/environments", None, 1)
