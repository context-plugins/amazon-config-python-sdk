<!-- Generated file — do not edit; regenerated with the SDK. -->

# ConnectorApi — operations

Accessor: `client.connector_api` · Source: `amazon_config/apis/connector_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.connector_api.delete_connector

- **Route**: `POST /#DeleteConnector`
- **Auth**: `sigv4`
- **Signature**: `def delete_connector(x_amz_target: XAmzTargetAwsConfigConnectorApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteConnectorErrorBody]`
- **Error**: `DeleteConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsConfigConnectorApiOrStr` | `amazon_config/models/enums/x_amz_target_aws_config_connector_api.py` |
| `DeleteConnectorErrorBody` | `amazon_config/errors/delete_connector_error.py` |

### client.connector_api.get_connector

- **Route**: `POST /#GetConnector`
- **Auth**: `sigv4`
- **Signature**: `def get_connector(x_amz_target: XAmzTargetGetConnectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetConnectorErrorBody]`
- **Error**: `GetConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetConnectorOrStr` | `amazon_config/models/enums/x_amz_target_get_connector.py` |
| `GetConnectorErrorBody` | `amazon_config/errors/get_connector_error.py` |

### client.connector_api.list_connectors

- **Route**: `POST /#ListConnectors`
- **Auth**: `sigv4`
- **Signature**: `def list_connectors(x_amz_target: XAmzTargetListConnectorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListConnectorsErrorBody]`
- **Error**: `ListConnectorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListConnectorsOrStr` | `amazon_config/models/enums/x_amz_target_list_connectors.py` |
| `ListConnectorsErrorBody` | `amazon_config/errors/list_connectors_error.py` |

### client.connector_api.put_connector

- **Route**: `POST /#PutConnector`
- **Auth**: `sigv4`
- **Signature**: `def put_connector(x_amz_target: XAmzTargetPutConnectorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutConnectorErrorBody]`
- **Error**: `PutConnectorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutConnectorOrStr` | `amazon_config/models/enums/x_amz_target_put_connector.py` |
| `PutConnectorErrorBody` | `amazon_config/errors/put_connector_error.py` |

