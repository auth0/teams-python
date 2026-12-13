from .conftest import get_client, verify_request_count

from auth0.teams import PublicCloudPayload


def test_tenants_list_() -> None:
    """Test list endpoint with WireMock"""
    test_id = "tenants.list_.0"
    client = get_client(test_id)
    client.tenants.list(
        take=1,
        from_="from",
        sort="sort",
        environment="US-3",
        environment_tag="development",
        locality="us",
        tenant_name="acme-development-tenant",
    )
    verify_request_count(
        test_id,
        "GET",
        "/api/v1/tenants",
        {
            "take": "1",
            "from": "from",
            "sort": "sort",
            "environment": "US-3",
            "environment_tag": "development",
            "locality": "us",
            "tenant_name": "acme-development-tenant",
        },
        1,
    )


def test_tenants_create() -> None:
    """Test create endpoint with WireMock"""
    test_id = "tenants.create.0"
    client = get_client(test_id)
    client.tenants.create(
        request=PublicCloudPayload(
            admin_email="admin_email",
            locality="us",
        ),
    )
    verify_request_count(test_id, "POST", "/api/v1/tenants", None, 1)


def test_tenants_get() -> None:
    """Test get endpoint with WireMock"""
    test_id = "tenants.get.0"
    client = get_client(test_id)
    client.tenants.get(
        tenant_id="538c9e21-e3d5-4ad6-b3d0-352c62369fb0",
    )
    verify_request_count(test_id, "GET", "/api/v1/tenants/538c9e21-e3d5-4ad6-b3d0-352c62369fb0", None, 1)


def test_tenants_delete() -> None:
    """Test delete endpoint with WireMock"""
    test_id = "tenants.delete.0"
    client = get_client(test_id)
    client.tenants.delete(
        tenant_id="538c9e21-e3d5-4ad6-b3d0-352c62369fb0",
    )
    verify_request_count(test_id, "DELETE", "/api/v1/tenants/538c9e21-e3d5-4ad6-b3d0-352c62369fb0", None, 1)
