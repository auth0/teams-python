from .conftest import get_client, verify_request_count


def test_tenants_members_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "tenants.members.list_.0"
    client = get_client(test_id)
    client.tenants.members.list(
        tenant_id="538c9e21-e3d5-4ad6-b3d0-352c62369fb0",
        take=1,
        from_="from",
    )
    verify_request_count(
        test_id, "GET", "/api/v1/tenants/538c9e21-e3d5-4ad6-b3d0-352c62369fb0/members", {"take": "1", "from": "from"}, 1
    )
