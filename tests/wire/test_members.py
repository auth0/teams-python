from .conftest import get_client, verify_request_count


def test_members_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "members.list_.0"
    client = get_client(test_id)
    client.members.list(
        take=1,
        from_="from",
    )
    verify_request_count(test_id, "GET", "/api/v1/members", {"take": "1", "from": "from"}, 1)


def test_members_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "members.get.0"
    client = get_client(test_id)
    client.members.get(
        member_id="member_id",
    )
    verify_request_count(test_id, "GET", "/api/v1/members/member_id", None, 1)
