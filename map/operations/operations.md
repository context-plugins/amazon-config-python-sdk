<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_config/apis/operations.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.associate_resource_types

- **Route**: `POST /#AssociateResourceTypes`
- **Auth**: `sigv4`
- **Signature**: `def associate_resource_types(x_amz_target: XAmzTargetAssociateResourceTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateResourceTypesErrorBody]`
- **Error**: `AssociateResourceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateResourceTypesOrStr` | `amazon_config/models/enums/x_amz_target_associate_resource_types.py` |
| `AssociateResourceTypesErrorBody` | `amazon_config/errors/associate_resource_types_error.py` |

### client.operations.delete_service_linked_configuration_recorder

- **Route**: `POST /#DeleteServiceLinkedConfigurationRecorder`
- **Auth**: `sigv4`
- **Signature**: `def delete_service_linked_configuration_recorder(x_amz_target: XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServiceLinkedConfigurationRecorderErrorBody]`
- **Error**: `DeleteServiceLinkedConfigurationRecorderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr` | `amazon_config/models/enums/x_amz_target_delete_service_linked_configuration_recorder.py` |
| `DeleteServiceLinkedConfigurationRecorderErrorBody` | `amazon_config/errors/delete_service_linked_configuration_recorder_error.py` |

### client.operations.deliver_config_snapshot2

- **Route**: `POST /#DeliverConfigSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def deliver_config_snapshot2(x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeliverConfigSnapshot2ErrorBody]`
- **Error**: `DeliverConfigSnapshot2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeliverConfigSnapshotOrStr` | `amazon_config/models/enums/x_amz_target_deliver_config_snapshot.py` |
| `DeliverConfigSnapshot2ErrorBody` | `amazon_config/errors/deliver_config_snapshot2_error.py` |

### client.operations.disassociate_resource_types

- **Route**: `POST /#DisassociateResourceTypes`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_resource_types(x_amz_target: XAmzTargetDisassociateResourceTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateResourceTypesErrorBody]`
- **Error**: `DisassociateResourceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateResourceTypesOrStr` | `amazon_config/models/enums/x_amz_target_disassociate_resource_types.py` |
| `DisassociateResourceTypesErrorBody` | `amazon_config/errors/disassociate_resource_types_error.py` |

### client.operations.list_configuration_recorders

- **Route**: `POST /#ListConfigurationRecorders`
- **Auth**: `sigv4`
- **Signature**: `def list_configuration_recorders(x_amz_target: XAmzTargetListConfigurationRecordersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListConfigurationRecordersErrorBody]`
- **Error**: `ListConfigurationRecordersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListConfigurationRecordersOrStr` | `amazon_config/models/enums/x_amz_target_list_configuration_recorders.py` |
| `ListConfigurationRecordersErrorBody` | `amazon_config/errors/list_configuration_recorders_error.py` |

### client.operations.put_service_linked_configuration_recorder

- **Route**: `POST /#PutServiceLinkedConfigurationRecorder`
- **Auth**: `sigv4`
- **Signature**: `def put_service_linked_configuration_recorder(x_amz_target: XAmzTargetPutServiceLinkedConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutServiceLinkedConfigurationRecorderErrorBody]`
- **Error**: `PutServiceLinkedConfigurationRecorderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutServiceLinkedConfigurationRecorderOrStr` | `amazon_config/models/enums/x_amz_target_put_service_linked_configuration_recorder.py` |
| `PutServiceLinkedConfigurationRecorderErrorBody` | `amazon_config/errors/put_service_linked_configuration_recorder_error.py` |

### client.operations.put_third_party_service_linked_configuration_recorder

- **Route**: `POST /#PutThirdPartyServiceLinkedConfigurationRecorder`
- **Auth**: `sigv4`
- **Signature**: `def put_third_party_service_linked_configuration_recorder(x_amz_target: XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutThirdPartyServiceLinkedConfigurationRecorderErrorBody]`
- **Error**: `PutThirdPartyServiceLinkedConfigurationRecorderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr` | `amazon_config/models/enums/x_amz_target_put_third_party_service_linked_configuration_recorder.py` |
| `PutThirdPartyServiceLinkedConfigurationRecorderErrorBody` | `amazon_config/errors/put_third_party_service_linked_configuration_recorder_error.py` |

### client.operations.select_aggregate_resource_config2

- **Route**: `POST /#SelectAggregateResourceConfig`
- **Auth**: `sigv4`
- **Signature**: `def select_aggregate_resource_config2(x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SelectAggregateResourceConfig2ErrorBody]`
- **Error**: `SelectAggregateResourceConfig2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSelectAggregateResourceConfigOrStr` | `amazon_config/models/enums/x_amz_target_select_aggregate_resource_config.py` |
| `SelectAggregateResourceConfig2ErrorBody` | `amazon_config/errors/select_aggregate_resource_config2_error.py` |

### client.operations.select_resource_config2

- **Route**: `POST /#SelectResourceConfig`
- **Auth**: `sigv4`
- **Signature**: `def select_resource_config2(x_amz_target: XAmzTargetSelectResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SelectResourceConfig2ErrorBody]`
- **Error**: `SelectResourceConfig2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSelectResourceConfigOrStr` | `amazon_config/models/enums/x_amz_target_select_resource_config.py` |
| `SelectResourceConfig2ErrorBody` | `amazon_config/errors/select_resource_config2_error.py` |

