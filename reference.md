# Reference
## Members
<details><summary><code>client.members.<a href="src/auth0.teams/members/client.py">list</a>(...) -> ListMembersResponseContent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint retrieves a paginated list of all members under the current team. It supports checkpoint-based pagination for efficient retrieval of large datasets
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from auth0.teams import Teams
from auth0.teams.environment import TeamsEnvironment

client = Teams(
    token="<token>",
    environment=TeamsEnvironment.DEFAULT,
)

client.members.list(
    take=1,
    from_="from",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**take:** `typing.Optional[int]` — Maximum number of items to return per page. Defaults to 50. Maximum 50
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Checkpoint cursor for pagination; use the 'next' value from a previous response to fetch the next page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.members.<a href="src/auth0.teams/members/client.py">get</a>(...) -> GetMembersResponseContent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the team member's identity and team-level role. Tenant access is retrieved via /api/v1/members/{member_id}/tenants/{environment}.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from auth0.teams import Teams
from auth0.teams.environment import TeamsEnvironment

client = Teams(
    token="<token>",
    environment=TeamsEnvironment.DEFAULT,
)

client.members.get(
    member_id="member_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**member_id:** `str` — The unique ID of the team member to retrieve.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tenants
<details><summary><code>client.tenants.<a href="src/auth0.teams/tenants/client.py">list</a>(...) -> ListTenantsResponseContent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint retrieves a paginated list of tenants for a specified team. It supports cursor-based pagination to ensure efficient data retrieval across large datasets. If the private cloud support beta is enabled for the team, the response includes both public and private tenants; otherwise, only public tenants are returned. To navigate results, the next cursor from the response should be used to fetch subsequent pages.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from auth0.teams import Teams
from auth0.teams.environment import TeamsEnvironment

client = Teams(
    token="<token>",
    environment=TeamsEnvironment.DEFAULT,
)

client.tenants.list(
    take=1,
    from_="from",
    sort="sort",
    environment="US-3",
    environment_tag="development",
    locality="us",
    tenant_name="acme-development-tenant",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**take:** `typing.Optional[int]` — Maximum number of items to return per page. Defaults to 50. Maximum 50
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Checkpoint cursor for pagination; use the 'next' value from a previous response to fetch the next page
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[str]` — Sort order for results using MongoDB-style syntax. Defaults to 'created_at:-1' (newest first, descending). Use 'created_at:1' for oldest first (ascending). Format: field:direction where direction is 1 (ascending) or -1 (descending).
    
</dd>
</dl>

<dl>
<dd>

**environment:** `typing.Optional[str]` — Filter tenants by environment. For public cloud tenants, use the short name (e.g., 'US-3', 'EU-1'). For private cloud tenants, use the space name (e.g., 'acme-dev').
    
</dd>
</dl>

<dl>
<dd>

**environment_tag:** `typing.Optional[EnvironmentTypeEnum]` — Filter tenants by environment tag
    
</dd>
</dl>

<dl>
<dd>

**locality:** `typing.Optional[str]` — Filter tenants by locality. For public cloud tenants, matches locality (e.g., 'us', 'eu'). For private cloud tenants, matches the space's primary locality (e.g., 'virginia', 'frankfurt').
    
</dd>
</dl>

<dl>
<dd>

**tenant_name:** `typing.Optional[TenantNamePrefix]` — Filter tenants by name prefix (case-sensitive).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tenants.<a href="src/auth0.teams/tenants/client.py">create</a>(...) -> CreateTenantsResponseContent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint creates a new tenant under your team. Upon successful creation, the response includes the tenant's details and management client credentials. The tenant type (public or private) is determined by the attributes in the request payload. Refer to the payload schema for required attributes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from auth0.teams import Teams, PublicCloudPayload
from auth0.teams.environment import TeamsEnvironment

client = Teams(
    token="<token>",
    environment=TeamsEnvironment.DEFAULT,
)

client.tenants.create(
    request=PublicCloudPayload(
        admin_email="admin_email",
        locality="us",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CreateTenantsRequestContent` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tenants.<a href="src/auth0.teams/tenants/client.py">get</a>(...) -> GetTenantsResponseContent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint retrieves all metadata for a specific tenant, including the tenant's unique ID, name, domain, environment, locality, environment type, and creation date. It is useful for obtaining comprehensive information about a tenant for display in dashboards, auditing, or automated management tasks. The response includes all relevant fields required to identify and manage the tenant programmatically
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from auth0.teams import Teams
from auth0.teams.environment import TeamsEnvironment

client = Teams(
    token="<token>",
    environment=TeamsEnvironment.DEFAULT,
)

client.tenants.get(
    tenant_id="538c9e21-e3d5-4ad6-b3d0-352c62369fb0",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant_id:** `TenantId` — The unique ID of the tenant to retrieve (UUID format)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tenants.<a href="src/auth0.teams/tenants/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Delete a tenant from the current team. Tenants tagged as Production cannot be deleted through this API. To protect a tenant from accidental deletion, tag it as Production via Tenant Settings. [Link](https://auth0.com/docs/get-started/tenant-settings#environment-tag).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from auth0.teams import Teams
from auth0.teams.environment import TeamsEnvironment

client = Teams(
    token="<token>",
    environment=TeamsEnvironment.DEFAULT,
)

client.tenants.delete(
    tenant_id="538c9e21-e3d5-4ad6-b3d0-352c62369fb0",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant_id:** `TenantId` — The id of the tenant to delete
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Environments
<details><summary><code>client.environments.<a href="src/auth0.teams/environments/client.py">list</a>() -> ListEnvironmentsResponseContent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint retrieves a list of host environment identifiers (e.g. 'prod-us-3', 'acme-dev') where tenants associated with the team exist. These identifiers are intended only for use with the /api/v1/members/{member_id}/tenants/{environment} endpoint to list a team member's tenant access, and are not valid for other environment inputs such as the environment filter on /api/v1/tenants.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from auth0.teams import Teams
from auth0.teams.environment import TeamsEnvironment

client = Teams(
    token="<token>",
    environment=TeamsEnvironment.DEFAULT,
)

client.environments.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Members Tenants
<details><summary><code>client.members.tenants.<a href="src/auth0.teams/members/tenants/client.py">list</a>(...) -> ListMembersTenantsResponseContent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint retrieves a list of all tenants within a specific environment that the team member has access to. The host environment identifier required for this request can be obtained using the /api/v1/environments endpoint.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from auth0.teams import Teams
from auth0.teams.environment import TeamsEnvironment

client = Teams(
    token="<token>",
    environment=TeamsEnvironment.DEFAULT,
)

client.members.tenants.list(
    member_id="member_id",
    environment="environment",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**member_id:** `str` — Unique ID of the team member.
    
</dd>
</dl>

<dl>
<dd>

**environment:** `str` — The cloud environment identifier (e.g. 'prod-us-3', 'prod-eu-1', 'acme-dev').
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tenants Members
<details><summary><code>client.tenants.members.<a href="src/auth0.teams/tenants/members/client.py">list</a>(...) -> ListTenantsMembersResponseContent</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

This endpoint retrieves a paginated list of all members for a specific tenant.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from auth0.teams import Teams
from auth0.teams.environment import TeamsEnvironment

client = Teams(
    token="<token>",
    environment=TeamsEnvironment.DEFAULT,
)

client.tenants.members.list(
    tenant_id="538c9e21-e3d5-4ad6-b3d0-352c62369fb0",
    take=1,
    from_="from",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**tenant_id:** `TenantId` — The unique ID of the tenant.
    
</dd>
</dl>

<dl>
<dd>

**take:** `typing.Optional[int]` — Maximum number of items to return per page. Defaults to 50. Maximum 50
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Checkpoint cursor for pagination; use the 'next' value from a previous response to fetch the next page
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

