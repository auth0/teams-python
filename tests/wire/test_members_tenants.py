from .conftest import get_client, verify_request_count


def test_members_tenants_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "members.tenants.list_.0"
    client = get_client(test_id)
    client.members.tenants.list(
        member_id="member_id",
        environment="environment",
    )
    verify_request_count(test_id, "GET", "/api/v1/members/member_id/tenants/environment", None, 1)
