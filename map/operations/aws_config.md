<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsConfig — operations

Accessor: `client.aws_config` · Source: `amazon_config/apis/aws_config.py` · 92 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_config.batch_get_aggregate_resource_config

- **Route**: `POST /#BatchGetAggregateResourceConfig`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_aggregate_resource_config(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetAggregateResourceConfigErrorBody]`
- **Error**: `BatchGetAggregateResourceConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_config/models/enums/x_amz_target.py` |
| `BatchGetAggregateResourceConfigErrorBody` | `amazon_config/errors/batch_get_aggregate_resource_config_error.py` |

### client.aws_config.batch_get_resource_config

- **Route**: `POST /#BatchGetResourceConfig`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_resource_config(x_amz_target: XAmzTargetBatchGetResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetResourceConfigErrorBody]`
- **Error**: `BatchGetResourceConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchGetResourceConfigOrStr` | `amazon_config/models/enums/x_amz_target_batch_get_resource_config.py` |
| `BatchGetResourceConfigErrorBody` | `amazon_config/errors/batch_get_resource_config_error.py` |

### client.aws_config.delete_aggregation_authorization

- **Route**: `POST /#DeleteAggregationAuthorization`
- **Auth**: `sigv4`
- **Signature**: `def delete_aggregation_authorization(x_amz_target: XAmzTargetDeleteAggregationAuthorizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAggregationAuthorizationErrorBody]`
- **Error**: `DeleteAggregationAuthorizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAggregationAuthorizationOrStr` | `amazon_config/models/enums/x_amz_target_delete_aggregation_authorization.py` |
| `DeleteAggregationAuthorizationErrorBody` | `amazon_config/errors/delete_aggregation_authorization_error.py` |

### client.aws_config.delete_config_rule

- **Route**: `POST /#DeleteConfigRule`
- **Auth**: `sigv4`
- **Signature**: `def delete_config_rule(x_amz_target: XAmzTargetDeleteConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteConfigRuleErrorBody]`
- **Error**: `DeleteConfigRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteConfigRuleOrStr` | `amazon_config/models/enums/x_amz_target_delete_config_rule.py` |
| `DeleteConfigRuleErrorBody` | `amazon_config/errors/delete_config_rule_error.py` |

### client.aws_config.delete_configuration_aggregator

- **Route**: `POST /#DeleteConfigurationAggregator`
- **Auth**: `sigv4`
- **Signature**: `def delete_configuration_aggregator(x_amz_target: XAmzTargetDeleteConfigurationAggregatorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteConfigurationAggregatorErrorBody]`
- **Error**: `DeleteConfigurationAggregatorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteConfigurationAggregatorOrStr` | `amazon_config/models/enums/x_amz_target_delete_configuration_aggregator.py` |
| `DeleteConfigurationAggregatorErrorBody` | `amazon_config/errors/delete_configuration_aggregator_error.py` |

### client.aws_config.delete_configuration_recorder

- **Route**: `POST /#DeleteConfigurationRecorder`
- **Auth**: `sigv4`
- **Signature**: `def delete_configuration_recorder(x_amz_target: XAmzTargetDeleteConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteConfigurationRecorderErrorBody]`
- **Error**: `DeleteConfigurationRecorderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteConfigurationRecorderOrStr` | `amazon_config/models/enums/x_amz_target_delete_configuration_recorder.py` |
| `DeleteConfigurationRecorderErrorBody` | `amazon_config/errors/delete_configuration_recorder_error.py` |

### client.aws_config.delete_conformance_pack

- **Route**: `POST /#DeleteConformancePack`
- **Auth**: `sigv4`
- **Signature**: `def delete_conformance_pack(x_amz_target: XAmzTargetDeleteConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteConformancePackErrorBody]`
- **Error**: `DeleteConformancePackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteConformancePackOrStr` | `amazon_config/models/enums/x_amz_target_delete_conformance_pack.py` |
| `DeleteConformancePackErrorBody` | `amazon_config/errors/delete_conformance_pack_error.py` |

### client.aws_config.delete_delivery_channel

- **Route**: `POST /#DeleteDeliveryChannel`
- **Auth**: `sigv4`
- **Signature**: `def delete_delivery_channel(x_amz_target: XAmzTargetDeleteDeliveryChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDeliveryChannelErrorBody]`
- **Error**: `DeleteDeliveryChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteDeliveryChannelOrStr` | `amazon_config/models/enums/x_amz_target_delete_delivery_channel.py` |
| `DeleteDeliveryChannelErrorBody` | `amazon_config/errors/delete_delivery_channel_error.py` |

### client.aws_config.delete_evaluation_results

- **Route**: `POST /#DeleteEvaluationResults`
- **Auth**: `sigv4`
- **Signature**: `def delete_evaluation_results(x_amz_target: XAmzTargetDeleteEvaluationResultsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEvaluationResultsErrorBody]`
- **Error**: `DeleteEvaluationResultsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteEvaluationResultsOrStr` | `amazon_config/models/enums/x_amz_target_delete_evaluation_results.py` |
| `DeleteEvaluationResultsErrorBody` | `amazon_config/errors/delete_evaluation_results_error.py` |

### client.aws_config.delete_organization_config_rule

- **Route**: `POST /#DeleteOrganizationConfigRule`
- **Auth**: `sigv4`
- **Signature**: `def delete_organization_config_rule(x_amz_target: XAmzTargetDeleteOrganizationConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteOrganizationConfigRuleErrorBody]`
- **Error**: `DeleteOrganizationConfigRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteOrganizationConfigRuleOrStr` | `amazon_config/models/enums/x_amz_target_delete_organization_config_rule.py` |
| `DeleteOrganizationConfigRuleErrorBody` | `amazon_config/errors/delete_organization_config_rule_error.py` |

### client.aws_config.delete_organization_conformance_pack

- **Route**: `POST /#DeleteOrganizationConformancePack`
- **Auth**: `sigv4`
- **Signature**: `def delete_organization_conformance_pack(x_amz_target: XAmzTargetDeleteOrganizationConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteOrganizationConformancePackErrorBody]`
- **Error**: `DeleteOrganizationConformancePackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteOrganizationConformancePackOrStr` | `amazon_config/models/enums/x_amz_target_delete_organization_conformance_pack.py` |
| `DeleteOrganizationConformancePackErrorBody` | `amazon_config/errors/delete_organization_conformance_pack_error.py` |

### client.aws_config.delete_pending_aggregation_request

- **Route**: `POST /#DeletePendingAggregationRequest`
- **Auth**: `sigv4`
- **Signature**: `def delete_pending_aggregation_request(x_amz_target: XAmzTargetDeletePendingAggregationRequestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePendingAggregationRequestErrorBody]`
- **Error**: `DeletePendingAggregationRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePendingAggregationRequestOrStr` | `amazon_config/models/enums/x_amz_target_delete_pending_aggregation_request.py` |
| `DeletePendingAggregationRequestErrorBody` | `amazon_config/errors/delete_pending_aggregation_request_error.py` |

### client.aws_config.delete_remediation_configuration

- **Route**: `POST /#DeleteRemediationConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def delete_remediation_configuration(x_amz_target: XAmzTargetDeleteRemediationConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRemediationConfigurationErrorBody]`
- **Error**: `DeleteRemediationConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRemediationConfigurationOrStr` | `amazon_config/models/enums/x_amz_target_delete_remediation_configuration.py` |
| `DeleteRemediationConfigurationErrorBody` | `amazon_config/errors/delete_remediation_configuration_error.py` |

### client.aws_config.delete_remediation_exceptions

- **Route**: `POST /#DeleteRemediationExceptions`
- **Auth**: `sigv4`
- **Signature**: `def delete_remediation_exceptions(x_amz_target: XAmzTargetDeleteRemediationExceptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRemediationExceptionsErrorBody]`
- **Error**: `DeleteRemediationExceptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRemediationExceptionsOrStr` | `amazon_config/models/enums/x_amz_target_delete_remediation_exceptions.py` |
| `DeleteRemediationExceptionsErrorBody` | `amazon_config/errors/delete_remediation_exceptions_error.py` |

### client.aws_config.delete_resource_config

- **Route**: `POST /#DeleteResourceConfig`
- **Auth**: `sigv4`
- **Signature**: `def delete_resource_config(x_amz_target: XAmzTargetDeleteResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteResourceConfigErrorBody]`
- **Error**: `DeleteResourceConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteResourceConfigOrStr` | `amazon_config/models/enums/x_amz_target_delete_resource_config.py` |
| `DeleteResourceConfigErrorBody` | `amazon_config/errors/delete_resource_config_error.py` |

### client.aws_config.delete_retention_configuration

- **Route**: `POST /#DeleteRetentionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def delete_retention_configuration(x_amz_target: XAmzTargetDeleteRetentionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRetentionConfigurationErrorBody]`
- **Error**: `DeleteRetentionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRetentionConfigurationOrStr` | `amazon_config/models/enums/x_amz_target_delete_retention_configuration.py` |
| `DeleteRetentionConfigurationErrorBody` | `amazon_config/errors/delete_retention_configuration_error.py` |

### client.aws_config.delete_stored_query

- **Route**: `POST /#DeleteStoredQuery`
- **Auth**: `sigv4`
- **Signature**: `def delete_stored_query(x_amz_target: XAmzTargetDeleteStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStoredQueryErrorBody]`
- **Error**: `DeleteStoredQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteStoredQueryOrStr` | `amazon_config/models/enums/x_amz_target_delete_stored_query.py` |
| `DeleteStoredQueryErrorBody` | `amazon_config/errors/delete_stored_query_error.py` |

### client.aws_config.deliver_config_snapshot

- **Route**: `POST /#DeliverConfigSnapshot`
- **Auth**: `sigv4`
- **Signature**: `def deliver_config_snapshot(x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeliverConfigSnapshotErrorBody]`
- **Error**: `DeliverConfigSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeliverConfigSnapshotOrStr` | `amazon_config/models/enums/x_amz_target_deliver_config_snapshot.py` |
| `DeliverConfigSnapshotErrorBody` | `amazon_config/errors/deliver_config_snapshot_error.py` |

### client.aws_config.describe_aggregate_compliance_by_config_rules

- **Route**: `POST /#DescribeAggregateComplianceByConfigRules`
- **Auth**: `sigv4`
- **Signature**: `def describe_aggregate_compliance_by_config_rules(x_amz_target: XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAggregateComplianceByConfigRulesErrorBody]`
- **Error**: `DescribeAggregateComplianceByConfigRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr` | `amazon_config/models/enums/x_amz_target_describe_aggregate_compliance_by_config_rules.py` |
| `DescribeAggregateComplianceByConfigRulesErrorBody` | `amazon_config/errors/describe_aggregate_compliance_by_config_rules_error.py` |

### client.aws_config.describe_aggregate_compliance_by_conformance_packs

- **Route**: `POST /#DescribeAggregateComplianceByConformancePacks`
- **Auth**: `sigv4`
- **Signature**: `def describe_aggregate_compliance_by_conformance_packs(x_amz_target: XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAggregateComplianceByConformancePacksErrorBody]`
- **Error**: `DescribeAggregateComplianceByConformancePacksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr` | `amazon_config/models/enums/x_amz_target_describe_aggregate_compliance_by_conformance_packs.py` |
| `DescribeAggregateComplianceByConformancePacksErrorBody` | `amazon_config/errors/describe_aggregate_compliance_by_conformance_packs_error.py` |

### client.aws_config.describe_aggregation_authorizations

- **Route**: `POST /#DescribeAggregationAuthorizations`
- **Auth**: `sigv4`
- **Signature**: `def describe_aggregation_authorizations(x_amz_target: XAmzTargetDescribeAggregationAuthorizationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAggregationAuthorizationsErrorBody]`
- **Error**: `DescribeAggregationAuthorizationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAggregationAuthorizationsOrStr` | `amazon_config/models/enums/x_amz_target_describe_aggregation_authorizations.py` |
| `DescribeAggregationAuthorizationsErrorBody` | `amazon_config/errors/describe_aggregation_authorizations_error.py` |

### client.aws_config.describe_compliance_by_config_rule

- **Route**: `POST /#DescribeComplianceByConfigRule`
- **Auth**: `sigv4`
- **Signature**: `def describe_compliance_by_config_rule(x_amz_target: XAmzTargetDescribeComplianceByConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeComplianceByConfigRuleErrorBody]`
- **Error**: `DescribeComplianceByConfigRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeComplianceByConfigRuleOrStr` | `amazon_config/models/enums/x_amz_target_describe_compliance_by_config_rule.py` |
| `DescribeComplianceByConfigRuleErrorBody` | `amazon_config/errors/describe_compliance_by_config_rule_error.py` |

### client.aws_config.describe_compliance_by_resource

- **Route**: `POST /#DescribeComplianceByResource`
- **Auth**: `sigv4`
- **Signature**: `def describe_compliance_by_resource(x_amz_target: XAmzTargetDescribeComplianceByResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeComplianceByResourceErrorBody]`
- **Error**: `DescribeComplianceByResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeComplianceByResourceOrStr` | `amazon_config/models/enums/x_amz_target_describe_compliance_by_resource.py` |
| `DescribeComplianceByResourceErrorBody` | `amazon_config/errors/describe_compliance_by_resource_error.py` |

### client.aws_config.describe_config_rule_evaluation_status

- **Route**: `POST /#DescribeConfigRuleEvaluationStatus`
- **Auth**: `sigv4`
- **Signature**: `def describe_config_rule_evaluation_status(x_amz_target: XAmzTargetDescribeConfigRuleEvaluationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConfigRuleEvaluationStatusErrorBody]`
- **Error**: `DescribeConfigRuleEvaluationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConfigRuleEvaluationStatusOrStr` | `amazon_config/models/enums/x_amz_target_describe_config_rule_evaluation_status.py` |
| `DescribeConfigRuleEvaluationStatusErrorBody` | `amazon_config/errors/describe_config_rule_evaluation_status_error.py` |

### client.aws_config.describe_config_rules

- **Route**: `POST /#DescribeConfigRules`
- **Auth**: `sigv4`
- **Signature**: `def describe_config_rules(x_amz_target: XAmzTargetDescribeConfigRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConfigRulesErrorBody]`
- **Error**: `DescribeConfigRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConfigRulesOrStr` | `amazon_config/models/enums/x_amz_target_describe_config_rules.py` |
| `DescribeConfigRulesErrorBody` | `amazon_config/errors/describe_config_rules_error.py` |

### client.aws_config.describe_configuration_aggregator_sources_status

- **Route**: `POST /#DescribeConfigurationAggregatorSourcesStatus`
- **Auth**: `sigv4`
- **Signature**: `def describe_configuration_aggregator_sources_status(x_amz_target: XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConfigurationAggregatorSourcesStatusErrorBody]`
- **Error**: `DescribeConfigurationAggregatorSourcesStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr` | `amazon_config/models/enums/x_amz_target_describe_configuration_aggregator_sources_status.py` |
| `DescribeConfigurationAggregatorSourcesStatusErrorBody` | `amazon_config/errors/describe_configuration_aggregator_sources_status_error.py` |

### client.aws_config.describe_configuration_aggregators

- **Route**: `POST /#DescribeConfigurationAggregators`
- **Auth**: `sigv4`
- **Signature**: `def describe_configuration_aggregators(x_amz_target: XAmzTargetDescribeConfigurationAggregatorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConfigurationAggregatorsErrorBody]`
- **Error**: `DescribeConfigurationAggregatorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConfigurationAggregatorsOrStr` | `amazon_config/models/enums/x_amz_target_describe_configuration_aggregators.py` |
| `DescribeConfigurationAggregatorsErrorBody` | `amazon_config/errors/describe_configuration_aggregators_error.py` |

### client.aws_config.describe_configuration_recorder_status

- **Route**: `POST /#DescribeConfigurationRecorderStatus`
- **Auth**: `sigv4`
- **Signature**: `def describe_configuration_recorder_status(x_amz_target: XAmzTargetDescribeConfigurationRecorderStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConfigurationRecorderStatusErrorBody]`
- **Error**: `DescribeConfigurationRecorderStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConfigurationRecorderStatusOrStr` | `amazon_config/models/enums/x_amz_target_describe_configuration_recorder_status.py` |
| `DescribeConfigurationRecorderStatusErrorBody` | `amazon_config/errors/describe_configuration_recorder_status_error.py` |

### client.aws_config.describe_configuration_recorders

- **Route**: `POST /#DescribeConfigurationRecorders`
- **Auth**: `sigv4`
- **Signature**: `def describe_configuration_recorders(x_amz_target: XAmzTargetDescribeConfigurationRecordersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConfigurationRecordersErrorBody]`
- **Error**: `DescribeConfigurationRecordersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConfigurationRecordersOrStr` | `amazon_config/models/enums/x_amz_target_describe_configuration_recorders.py` |
| `DescribeConfigurationRecordersErrorBody` | `amazon_config/errors/describe_configuration_recorders_error.py` |

### client.aws_config.describe_conformance_pack_compliance

- **Route**: `POST /#DescribeConformancePackCompliance`
- **Auth**: `sigv4`
- **Signature**: `def describe_conformance_pack_compliance(x_amz_target: XAmzTargetDescribeConformancePackComplianceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConformancePackComplianceErrorBody]`
- **Error**: `DescribeConformancePackComplianceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConformancePackComplianceOrStr` | `amazon_config/models/enums/x_amz_target_describe_conformance_pack_compliance.py` |
| `DescribeConformancePackComplianceErrorBody` | `amazon_config/errors/describe_conformance_pack_compliance_error.py` |

### client.aws_config.describe_conformance_pack_status

- **Route**: `POST /#DescribeConformancePackStatus`
- **Auth**: `sigv4`
- **Signature**: `def describe_conformance_pack_status(x_amz_target: XAmzTargetDescribeConformancePackStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConformancePackStatusErrorBody]`
- **Error**: `DescribeConformancePackStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConformancePackStatusOrStr` | `amazon_config/models/enums/x_amz_target_describe_conformance_pack_status.py` |
| `DescribeConformancePackStatusErrorBody` | `amazon_config/errors/describe_conformance_pack_status_error.py` |

### client.aws_config.describe_conformance_packs

- **Route**: `POST /#DescribeConformancePacks`
- **Auth**: `sigv4`
- **Signature**: `def describe_conformance_packs(x_amz_target: XAmzTargetDescribeConformancePacksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeConformancePacksErrorBody]`
- **Error**: `DescribeConformancePacksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeConformancePacksOrStr` | `amazon_config/models/enums/x_amz_target_describe_conformance_packs.py` |
| `DescribeConformancePacksErrorBody` | `amazon_config/errors/describe_conformance_packs_error.py` |

### client.aws_config.describe_delivery_channel_status

- **Route**: `POST /#DescribeDeliveryChannelStatus`
- **Auth**: `sigv4`
- **Signature**: `def describe_delivery_channel_status(x_amz_target: XAmzTargetDescribeDeliveryChannelStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDeliveryChannelStatusErrorBody]`
- **Error**: `DescribeDeliveryChannelStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDeliveryChannelStatusOrStr` | `amazon_config/models/enums/x_amz_target_describe_delivery_channel_status.py` |
| `DescribeDeliveryChannelStatusErrorBody` | `amazon_config/errors/describe_delivery_channel_status_error.py` |

### client.aws_config.describe_delivery_channels

- **Route**: `POST /#DescribeDeliveryChannels`
- **Auth**: `sigv4`
- **Signature**: `def describe_delivery_channels(x_amz_target: XAmzTargetDescribeDeliveryChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDeliveryChannelsErrorBody]`
- **Error**: `DescribeDeliveryChannelsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeDeliveryChannelsOrStr` | `amazon_config/models/enums/x_amz_target_describe_delivery_channels.py` |
| `DescribeDeliveryChannelsErrorBody` | `amazon_config/errors/describe_delivery_channels_error.py` |

### client.aws_config.describe_organization_config_rule_statuses

- **Route**: `POST /#DescribeOrganizationConfigRuleStatuses`
- **Auth**: `sigv4`
- **Signature**: `def describe_organization_config_rule_statuses(x_amz_target: XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeOrganizationConfigRuleStatusesErrorBody]`
- **Error**: `DescribeOrganizationConfigRuleStatusesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr` | `amazon_config/models/enums/x_amz_target_describe_organization_config_rule_statuses.py` |
| `DescribeOrganizationConfigRuleStatusesErrorBody` | `amazon_config/errors/describe_organization_config_rule_statuses_error.py` |

### client.aws_config.describe_organization_config_rules

- **Route**: `POST /#DescribeOrganizationConfigRules`
- **Auth**: `sigv4`
- **Signature**: `def describe_organization_config_rules(x_amz_target: XAmzTargetDescribeOrganizationConfigRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeOrganizationConfigRulesErrorBody]`
- **Error**: `DescribeOrganizationConfigRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeOrganizationConfigRulesOrStr` | `amazon_config/models/enums/x_amz_target_describe_organization_config_rules.py` |
| `DescribeOrganizationConfigRulesErrorBody` | `amazon_config/errors/describe_organization_config_rules_error.py` |

### client.aws_config.describe_organization_conformance_pack_statuses

- **Route**: `POST /#DescribeOrganizationConformancePackStatuses`
- **Auth**: `sigv4`
- **Signature**: `def describe_organization_conformance_pack_statuses(x_amz_target: XAmzTargetDescribeOrganizationConformancePackStatusesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeOrganizationConformancePackStatusesErrorBody]`
- **Error**: `DescribeOrganizationConformancePackStatusesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeOrganizationConformancePackStatusesOrStr` | `amazon_config/models/enums/x_amz_target_describe_organization_conformance_pack_statuses.py` |
| `DescribeOrganizationConformancePackStatusesErrorBody` | `amazon_config/errors/describe_organization_conformance_pack_statuses_error.py` |

### client.aws_config.describe_organization_conformance_packs

- **Route**: `POST /#DescribeOrganizationConformancePacks`
- **Auth**: `sigv4`
- **Signature**: `def describe_organization_conformance_packs(x_amz_target: XAmzTargetDescribeOrganizationConformancePacksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeOrganizationConformancePacksErrorBody]`
- **Error**: `DescribeOrganizationConformancePacksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeOrganizationConformancePacksOrStr` | `amazon_config/models/enums/x_amz_target_describe_organization_conformance_packs.py` |
| `DescribeOrganizationConformancePacksErrorBody` | `amazon_config/errors/describe_organization_conformance_packs_error.py` |

### client.aws_config.describe_pending_aggregation_requests

- **Route**: `POST /#DescribePendingAggregationRequests`
- **Auth**: `sigv4`
- **Signature**: `def describe_pending_aggregation_requests(x_amz_target: XAmzTargetDescribePendingAggregationRequestsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePendingAggregationRequestsErrorBody]`
- **Error**: `DescribePendingAggregationRequestsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePendingAggregationRequestsOrStr` | `amazon_config/models/enums/x_amz_target_describe_pending_aggregation_requests.py` |
| `DescribePendingAggregationRequestsErrorBody` | `amazon_config/errors/describe_pending_aggregation_requests_error.py` |

### client.aws_config.describe_remediation_configurations

- **Route**: `POST /#DescribeRemediationConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def describe_remediation_configurations(x_amz_target: XAmzTargetDescribeRemediationConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRemediationConfigurationsOrStr` | `amazon_config/models/enums/x_amz_target_describe_remediation_configurations.py` |

### client.aws_config.describe_remediation_exceptions

- **Route**: `POST /#DescribeRemediationExceptions`
- **Auth**: `sigv4`
- **Signature**: `def describe_remediation_exceptions(x_amz_target: XAmzTargetDescribeRemediationExceptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRemediationExceptionsErrorBody]`
- **Error**: `DescribeRemediationExceptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRemediationExceptionsOrStr` | `amazon_config/models/enums/x_amz_target_describe_remediation_exceptions.py` |
| `DescribeRemediationExceptionsErrorBody` | `amazon_config/errors/describe_remediation_exceptions_error.py` |

### client.aws_config.describe_remediation_execution_status

- **Route**: `POST /#DescribeRemediationExecutionStatus`
- **Auth**: `sigv4`
- **Signature**: `def describe_remediation_execution_status(x_amz_target: XAmzTargetDescribeRemediationExecutionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRemediationExecutionStatusErrorBody]`
- **Error**: `DescribeRemediationExecutionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRemediationExecutionStatusOrStr` | `amazon_config/models/enums/x_amz_target_describe_remediation_execution_status.py` |
| `DescribeRemediationExecutionStatusErrorBody` | `amazon_config/errors/describe_remediation_execution_status_error.py` |

### client.aws_config.describe_retention_configurations

- **Route**: `POST /#DescribeRetentionConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def describe_retention_configurations(x_amz_target: XAmzTargetDescribeRetentionConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRetentionConfigurationsErrorBody]`
- **Error**: `DescribeRetentionConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRetentionConfigurationsOrStr` | `amazon_config/models/enums/x_amz_target_describe_retention_configurations.py` |
| `DescribeRetentionConfigurationsErrorBody` | `amazon_config/errors/describe_retention_configurations_error.py` |

### client.aws_config.get_aggregate_compliance_details_by_config_rule

- **Route**: `POST /#GetAggregateComplianceDetailsByConfigRule`
- **Auth**: `sigv4`
- **Signature**: `def get_aggregate_compliance_details_by_config_rule(x_amz_target: XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAggregateComplianceDetailsByConfigRuleErrorBody]`
- **Error**: `GetAggregateComplianceDetailsByConfigRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr` | `amazon_config/models/enums/x_amz_target_get_aggregate_compliance_details_by_config_rule.py` |
| `GetAggregateComplianceDetailsByConfigRuleErrorBody` | `amazon_config/errors/get_aggregate_compliance_details_by_config_rule_error.py` |

### client.aws_config.get_aggregate_config_rule_compliance_summary

- **Route**: `POST /#GetAggregateConfigRuleComplianceSummary`
- **Auth**: `sigv4`
- **Signature**: `def get_aggregate_config_rule_compliance_summary(x_amz_target: XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAggregateConfigRuleComplianceSummaryErrorBody]`
- **Error**: `GetAggregateConfigRuleComplianceSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr` | `amazon_config/models/enums/x_amz_target_get_aggregate_config_rule_compliance_summary.py` |
| `GetAggregateConfigRuleComplianceSummaryErrorBody` | `amazon_config/errors/get_aggregate_config_rule_compliance_summary_error.py` |

### client.aws_config.get_aggregate_conformance_pack_compliance_summary

- **Route**: `POST /#GetAggregateConformancePackComplianceSummary`
- **Auth**: `sigv4`
- **Signature**: `def get_aggregate_conformance_pack_compliance_summary(x_amz_target: XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAggregateConformancePackComplianceSummaryErrorBody]`
- **Error**: `GetAggregateConformancePackComplianceSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr` | `amazon_config/models/enums/x_amz_target_get_aggregate_conformance_pack_compliance_summary.py` |
| `GetAggregateConformancePackComplianceSummaryErrorBody` | `amazon_config/errors/get_aggregate_conformance_pack_compliance_summary_error.py` |

### client.aws_config.get_aggregate_discovered_resource_counts

- **Route**: `POST /#GetAggregateDiscoveredResourceCounts`
- **Auth**: `sigv4`
- **Signature**: `def get_aggregate_discovered_resource_counts(x_amz_target: XAmzTargetGetAggregateDiscoveredResourceCountsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAggregateDiscoveredResourceCountsErrorBody]`
- **Error**: `GetAggregateDiscoveredResourceCountsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAggregateDiscoveredResourceCountsOrStr` | `amazon_config/models/enums/x_amz_target_get_aggregate_discovered_resource_counts.py` |
| `GetAggregateDiscoveredResourceCountsErrorBody` | `amazon_config/errors/get_aggregate_discovered_resource_counts_error.py` |

### client.aws_config.get_aggregate_resource_config

- **Route**: `POST /#GetAggregateResourceConfig`
- **Auth**: `sigv4`
- **Signature**: `def get_aggregate_resource_config(x_amz_target: XAmzTargetGetAggregateResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAggregateResourceConfigErrorBody]`
- **Error**: `GetAggregateResourceConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetAggregateResourceConfigOrStr` | `amazon_config/models/enums/x_amz_target_get_aggregate_resource_config.py` |
| `GetAggregateResourceConfigErrorBody` | `amazon_config/errors/get_aggregate_resource_config_error.py` |

### client.aws_config.get_compliance_details_by_config_rule

- **Route**: `POST /#GetComplianceDetailsByConfigRule`
- **Auth**: `sigv4`
- **Signature**: `def get_compliance_details_by_config_rule(x_amz_target: XAmzTargetGetComplianceDetailsByConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetComplianceDetailsByConfigRuleErrorBody]`
- **Error**: `GetComplianceDetailsByConfigRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetComplianceDetailsByConfigRuleOrStr` | `amazon_config/models/enums/x_amz_target_get_compliance_details_by_config_rule.py` |
| `GetComplianceDetailsByConfigRuleErrorBody` | `amazon_config/errors/get_compliance_details_by_config_rule_error.py` |

### client.aws_config.get_compliance_details_by_resource

- **Route**: `POST /#GetComplianceDetailsByResource`
- **Auth**: `sigv4`
- **Signature**: `def get_compliance_details_by_resource(x_amz_target: XAmzTargetGetComplianceDetailsByResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetComplianceDetailsByResourceErrorBody]`
- **Error**: `GetComplianceDetailsByResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetComplianceDetailsByResourceOrStr` | `amazon_config/models/enums/x_amz_target_get_compliance_details_by_resource.py` |
| `GetComplianceDetailsByResourceErrorBody` | `amazon_config/errors/get_compliance_details_by_resource_error.py` |

### client.aws_config.get_compliance_summary_by_config_rule

- **Route**: `POST /#GetComplianceSummaryByConfigRule`
- **Auth**: `sigv4`
- **Signature**: `def get_compliance_summary_by_config_rule(x_amz_target: XAmzTargetGetComplianceSummaryByConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetGetComplianceSummaryByConfigRuleOrStr` | `amazon_config/models/enums/x_amz_target_get_compliance_summary_by_config_rule.py` |

### client.aws_config.get_compliance_summary_by_resource_type

- **Route**: `POST /#GetComplianceSummaryByResourceType`
- **Auth**: `sigv4`
- **Signature**: `def get_compliance_summary_by_resource_type(x_amz_target: XAmzTargetGetComplianceSummaryByResourceTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetComplianceSummaryByResourceTypeErrorBody]`
- **Error**: `GetComplianceSummaryByResourceTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetComplianceSummaryByResourceTypeOrStr` | `amazon_config/models/enums/x_amz_target_get_compliance_summary_by_resource_type.py` |
| `GetComplianceSummaryByResourceTypeErrorBody` | `amazon_config/errors/get_compliance_summary_by_resource_type_error.py` |

### client.aws_config.get_conformance_pack_compliance_details

- **Route**: `POST /#GetConformancePackComplianceDetails`
- **Auth**: `sigv4`
- **Signature**: `def get_conformance_pack_compliance_details(x_amz_target: XAmzTargetGetConformancePackComplianceDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetConformancePackComplianceDetailsErrorBody]`
- **Error**: `GetConformancePackComplianceDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetConformancePackComplianceDetailsOrStr` | `amazon_config/models/enums/x_amz_target_get_conformance_pack_compliance_details.py` |
| `GetConformancePackComplianceDetailsErrorBody` | `amazon_config/errors/get_conformance_pack_compliance_details_error.py` |

### client.aws_config.get_conformance_pack_compliance_summary

- **Route**: `POST /#GetConformancePackComplianceSummary`
- **Auth**: `sigv4`
- **Signature**: `def get_conformance_pack_compliance_summary(x_amz_target: XAmzTargetGetConformancePackComplianceSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetConformancePackComplianceSummaryErrorBody]`
- **Error**: `GetConformancePackComplianceSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetConformancePackComplianceSummaryOrStr` | `amazon_config/models/enums/x_amz_target_get_conformance_pack_compliance_summary.py` |
| `GetConformancePackComplianceSummaryErrorBody` | `amazon_config/errors/get_conformance_pack_compliance_summary_error.py` |

### client.aws_config.get_custom_rule_policy

- **Route**: `POST /#GetCustomRulePolicy`
- **Auth**: `sigv4`
- **Signature**: `def get_custom_rule_policy(x_amz_target: XAmzTargetGetCustomRulePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCustomRulePolicyErrorBody]`
- **Error**: `GetCustomRulePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCustomRulePolicyOrStr` | `amazon_config/models/enums/x_amz_target_get_custom_rule_policy.py` |
| `GetCustomRulePolicyErrorBody` | `amazon_config/errors/get_custom_rule_policy_error.py` |

### client.aws_config.get_discovered_resource_counts

- **Route**: `POST /#GetDiscoveredResourceCounts`
- **Auth**: `sigv4`
- **Signature**: `def get_discovered_resource_counts(x_amz_target: XAmzTargetGetDiscoveredResourceCountsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDiscoveredResourceCountsErrorBody]`
- **Error**: `GetDiscoveredResourceCountsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDiscoveredResourceCountsOrStr` | `amazon_config/models/enums/x_amz_target_get_discovered_resource_counts.py` |
| `GetDiscoveredResourceCountsErrorBody` | `amazon_config/errors/get_discovered_resource_counts_error.py` |

### client.aws_config.get_organization_config_rule_detailed_status

- **Route**: `POST /#GetOrganizationConfigRuleDetailedStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_organization_config_rule_detailed_status(x_amz_target: XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOrganizationConfigRuleDetailedStatusErrorBody]`
- **Error**: `GetOrganizationConfigRuleDetailedStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr` | `amazon_config/models/enums/x_amz_target_get_organization_config_rule_detailed_status.py` |
| `GetOrganizationConfigRuleDetailedStatusErrorBody` | `amazon_config/errors/get_organization_config_rule_detailed_status_error.py` |

### client.aws_config.get_organization_conformance_pack_detailed_status

- **Route**: `POST /#GetOrganizationConformancePackDetailedStatus`
- **Auth**: `sigv4`
- **Signature**: `def get_organization_conformance_pack_detailed_status(x_amz_target: XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOrganizationConformancePackDetailedStatusErrorBody]`
- **Error**: `GetOrganizationConformancePackDetailedStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr` | `amazon_config/models/enums/x_amz_target_get_organization_conformance_pack_detailed_status.py` |
| `GetOrganizationConformancePackDetailedStatusErrorBody` | `amazon_config/errors/get_organization_conformance_pack_detailed_status_error.py` |

### client.aws_config.get_organization_custom_rule_policy

- **Route**: `POST /#GetOrganizationCustomRulePolicy`
- **Auth**: `sigv4`
- **Signature**: `def get_organization_custom_rule_policy(x_amz_target: XAmzTargetGetOrganizationCustomRulePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOrganizationCustomRulePolicyErrorBody]`
- **Error**: `GetOrganizationCustomRulePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOrganizationCustomRulePolicyOrStr` | `amazon_config/models/enums/x_amz_target_get_organization_custom_rule_policy.py` |
| `GetOrganizationCustomRulePolicyErrorBody` | `amazon_config/errors/get_organization_custom_rule_policy_error.py` |

### client.aws_config.get_resource_config_history

- **Route**: `POST /#GetResourceConfigHistory`
- **Auth**: `sigv4`
- **Signature**: `def get_resource_config_history(x_amz_target: XAmzTargetGetResourceConfigHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetResourceConfigHistoryErrorBody]`
- **Error**: `GetResourceConfigHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetResourceConfigHistoryOrStr` | `amazon_config/models/enums/x_amz_target_get_resource_config_history.py` |
| `GetResourceConfigHistoryErrorBody` | `amazon_config/errors/get_resource_config_history_error.py` |

### client.aws_config.get_resource_evaluation_summary

- **Route**: `POST /#GetResourceEvaluationSummary`
- **Auth**: `sigv4`
- **Signature**: `def get_resource_evaluation_summary(x_amz_target: XAmzTargetGetResourceEvaluationSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetResourceEvaluationSummaryErrorBody]`
- **Error**: `GetResourceEvaluationSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetResourceEvaluationSummaryOrStr` | `amazon_config/models/enums/x_amz_target_get_resource_evaluation_summary.py` |
| `GetResourceEvaluationSummaryErrorBody` | `amazon_config/errors/get_resource_evaluation_summary_error.py` |

### client.aws_config.get_stored_query

- **Route**: `POST /#GetStoredQuery`
- **Auth**: `sigv4`
- **Signature**: `def get_stored_query(x_amz_target: XAmzTargetGetStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetStoredQueryErrorBody]`
- **Error**: `GetStoredQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetStoredQueryOrStr` | `amazon_config/models/enums/x_amz_target_get_stored_query.py` |
| `GetStoredQueryErrorBody` | `amazon_config/errors/get_stored_query_error.py` |

### client.aws_config.list_aggregate_discovered_resources

- **Route**: `POST /#ListAggregateDiscoveredResources`
- **Auth**: `sigv4`
- **Signature**: `def list_aggregate_discovered_resources(x_amz_target: XAmzTargetListAggregateDiscoveredResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAggregateDiscoveredResourcesErrorBody]`
- **Error**: `ListAggregateDiscoveredResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAggregateDiscoveredResourcesOrStr` | `amazon_config/models/enums/x_amz_target_list_aggregate_discovered_resources.py` |
| `ListAggregateDiscoveredResourcesErrorBody` | `amazon_config/errors/list_aggregate_discovered_resources_error.py` |

### client.aws_config.list_conformance_pack_compliance_scores

- **Route**: `POST /#ListConformancePackComplianceScores`
- **Auth**: `sigv4`
- **Signature**: `def list_conformance_pack_compliance_scores(x_amz_target: XAmzTargetListConformancePackComplianceScoresOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListConformancePackComplianceScoresErrorBody]`
- **Error**: `ListConformancePackComplianceScoresErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListConformancePackComplianceScoresOrStr` | `amazon_config/models/enums/x_amz_target_list_conformance_pack_compliance_scores.py` |
| `ListConformancePackComplianceScoresErrorBody` | `amazon_config/errors/list_conformance_pack_compliance_scores_error.py` |

### client.aws_config.list_discovered_resources

- **Route**: `POST /#ListDiscoveredResources`
- **Auth**: `sigv4`
- **Signature**: `def list_discovered_resources(x_amz_target: XAmzTargetListDiscoveredResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDiscoveredResourcesErrorBody]`
- **Error**: `ListDiscoveredResourcesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDiscoveredResourcesOrStr` | `amazon_config/models/enums/x_amz_target_list_discovered_resources.py` |
| `ListDiscoveredResourcesErrorBody` | `amazon_config/errors/list_discovered_resources_error.py` |

### client.aws_config.list_resource_evaluations

- **Route**: `POST /#ListResourceEvaluations`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_evaluations(x_amz_target: XAmzTargetListResourceEvaluationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListResourceEvaluationsErrorBody]`
- **Error**: `ListResourceEvaluationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListResourceEvaluationsOrStr` | `amazon_config/models/enums/x_amz_target_list_resource_evaluations.py` |
| `ListResourceEvaluationsErrorBody` | `amazon_config/errors/list_resource_evaluations_error.py` |

### client.aws_config.list_stored_queries

- **Route**: `POST /#ListStoredQueries`
- **Auth**: `sigv4`
- **Signature**: `def list_stored_queries(x_amz_target: XAmzTargetListStoredQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStoredQueriesErrorBody]`
- **Error**: `ListStoredQueriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListStoredQueriesOrStr` | `amazon_config/models/enums/x_amz_target_list_stored_queries.py` |
| `ListStoredQueriesErrorBody` | `amazon_config/errors/list_stored_queries_error.py` |

### client.aws_config.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_config/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_config/errors/list_tags_for_resource_error.py` |

### client.aws_config.put_aggregation_authorization

- **Route**: `POST /#PutAggregationAuthorization`
- **Auth**: `sigv4`
- **Signature**: `def put_aggregation_authorization(x_amz_target: XAmzTargetPutAggregationAuthorizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAggregationAuthorizationErrorBody]`
- **Error**: `PutAggregationAuthorizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutAggregationAuthorizationOrStr` | `amazon_config/models/enums/x_amz_target_put_aggregation_authorization.py` |
| `PutAggregationAuthorizationErrorBody` | `amazon_config/errors/put_aggregation_authorization_error.py` |

### client.aws_config.put_config_rule

- **Route**: `POST /#PutConfigRule`
- **Auth**: `sigv4`
- **Signature**: `def put_config_rule(x_amz_target: XAmzTargetPutConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutConfigRuleErrorBody]`
- **Error**: `PutConfigRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutConfigRuleOrStr` | `amazon_config/models/enums/x_amz_target_put_config_rule.py` |
| `PutConfigRuleErrorBody` | `amazon_config/errors/put_config_rule_error.py` |

### client.aws_config.put_configuration_aggregator

- **Route**: `POST /#PutConfigurationAggregator`
- **Auth**: `sigv4`
- **Signature**: `def put_configuration_aggregator(x_amz_target: XAmzTargetPutConfigurationAggregatorOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutConfigurationAggregatorErrorBody]`
- **Error**: `PutConfigurationAggregatorErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutConfigurationAggregatorOrStr` | `amazon_config/models/enums/x_amz_target_put_configuration_aggregator.py` |
| `PutConfigurationAggregatorErrorBody` | `amazon_config/errors/put_configuration_aggregator_error.py` |

### client.aws_config.put_configuration_recorder

- **Route**: `POST /#PutConfigurationRecorder`
- **Auth**: `sigv4`
- **Signature**: `def put_configuration_recorder(x_amz_target: XAmzTargetPutConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutConfigurationRecorderErrorBody]`
- **Error**: `PutConfigurationRecorderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutConfigurationRecorderOrStr` | `amazon_config/models/enums/x_amz_target_put_configuration_recorder.py` |
| `PutConfigurationRecorderErrorBody` | `amazon_config/errors/put_configuration_recorder_error.py` |

### client.aws_config.put_conformance_pack

- **Route**: `POST /#PutConformancePack`
- **Auth**: `sigv4`
- **Signature**: `def put_conformance_pack(x_amz_target: XAmzTargetPutConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutConformancePackErrorBody]`
- **Error**: `PutConformancePackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutConformancePackOrStr` | `amazon_config/models/enums/x_amz_target_put_conformance_pack.py` |
| `PutConformancePackErrorBody` | `amazon_config/errors/put_conformance_pack_error.py` |

### client.aws_config.put_delivery_channel

- **Route**: `POST /#PutDeliveryChannel`
- **Auth**: `sigv4`
- **Signature**: `def put_delivery_channel(x_amz_target: XAmzTargetPutDeliveryChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutDeliveryChannelErrorBody]`
- **Error**: `PutDeliveryChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutDeliveryChannelOrStr` | `amazon_config/models/enums/x_amz_target_put_delivery_channel.py` |
| `PutDeliveryChannelErrorBody` | `amazon_config/errors/put_delivery_channel_error.py` |

### client.aws_config.put_evaluations

- **Route**: `POST /#PutEvaluations`
- **Auth**: `sigv4`
- **Signature**: `def put_evaluations(x_amz_target: XAmzTargetPutEvaluationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutEvaluationsErrorBody]`
- **Error**: `PutEvaluationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutEvaluationsOrStr` | `amazon_config/models/enums/x_amz_target_put_evaluations.py` |
| `PutEvaluationsErrorBody` | `amazon_config/errors/put_evaluations_error.py` |

### client.aws_config.put_external_evaluation

- **Route**: `POST /#PutExternalEvaluation`
- **Auth**: `sigv4`
- **Signature**: `def put_external_evaluation(x_amz_target: XAmzTargetPutExternalEvaluationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutExternalEvaluationErrorBody]`
- **Error**: `PutExternalEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutExternalEvaluationOrStr` | `amazon_config/models/enums/x_amz_target_put_external_evaluation.py` |
| `PutExternalEvaluationErrorBody` | `amazon_config/errors/put_external_evaluation_error.py` |

### client.aws_config.put_organization_config_rule

- **Route**: `POST /#PutOrganizationConfigRule`
- **Auth**: `sigv4`
- **Signature**: `def put_organization_config_rule(x_amz_target: XAmzTargetPutOrganizationConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutOrganizationConfigRuleErrorBody]`
- **Error**: `PutOrganizationConfigRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutOrganizationConfigRuleOrStr` | `amazon_config/models/enums/x_amz_target_put_organization_config_rule.py` |
| `PutOrganizationConfigRuleErrorBody` | `amazon_config/errors/put_organization_config_rule_error.py` |

### client.aws_config.put_organization_conformance_pack

- **Route**: `POST /#PutOrganizationConformancePack`
- **Auth**: `sigv4`
- **Signature**: `def put_organization_conformance_pack(x_amz_target: XAmzTargetPutOrganizationConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutOrganizationConformancePackErrorBody]`
- **Error**: `PutOrganizationConformancePackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutOrganizationConformancePackOrStr` | `amazon_config/models/enums/x_amz_target_put_organization_conformance_pack.py` |
| `PutOrganizationConformancePackErrorBody` | `amazon_config/errors/put_organization_conformance_pack_error.py` |

### client.aws_config.put_remediation_configurations

- **Route**: `POST /#PutRemediationConfigurations`
- **Auth**: `sigv4`
- **Signature**: `def put_remediation_configurations(x_amz_target: XAmzTargetPutRemediationConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRemediationConfigurationsErrorBody]`
- **Error**: `PutRemediationConfigurationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRemediationConfigurationsOrStr` | `amazon_config/models/enums/x_amz_target_put_remediation_configurations.py` |
| `PutRemediationConfigurationsErrorBody` | `amazon_config/errors/put_remediation_configurations_error.py` |

### client.aws_config.put_remediation_exceptions

- **Route**: `POST /#PutRemediationExceptions`
- **Auth**: `sigv4`
- **Signature**: `def put_remediation_exceptions(x_amz_target: XAmzTargetPutRemediationExceptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRemediationExceptionsErrorBody]`
- **Error**: `PutRemediationExceptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRemediationExceptionsOrStr` | `amazon_config/models/enums/x_amz_target_put_remediation_exceptions.py` |
| `PutRemediationExceptionsErrorBody` | `amazon_config/errors/put_remediation_exceptions_error.py` |

### client.aws_config.put_resource_config

- **Route**: `POST /#PutResourceConfig`
- **Auth**: `sigv4`
- **Signature**: `def put_resource_config(x_amz_target: XAmzTargetPutResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutResourceConfigErrorBody]`
- **Error**: `PutResourceConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutResourceConfigOrStr` | `amazon_config/models/enums/x_amz_target_put_resource_config.py` |
| `PutResourceConfigErrorBody` | `amazon_config/errors/put_resource_config_error.py` |

### client.aws_config.put_retention_configuration

- **Route**: `POST /#PutRetentionConfiguration`
- **Auth**: `sigv4`
- **Signature**: `def put_retention_configuration(x_amz_target: XAmzTargetPutRetentionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRetentionConfigurationErrorBody]`
- **Error**: `PutRetentionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRetentionConfigurationOrStr` | `amazon_config/models/enums/x_amz_target_put_retention_configuration.py` |
| `PutRetentionConfigurationErrorBody` | `amazon_config/errors/put_retention_configuration_error.py` |

### client.aws_config.put_stored_query

- **Route**: `POST /#PutStoredQuery`
- **Auth**: `sigv4`
- **Signature**: `def put_stored_query(x_amz_target: XAmzTargetPutStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutStoredQueryErrorBody]`
- **Error**: `PutStoredQueryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutStoredQueryOrStr` | `amazon_config/models/enums/x_amz_target_put_stored_query.py` |
| `PutStoredQueryErrorBody` | `amazon_config/errors/put_stored_query_error.py` |

### client.aws_config.select_aggregate_resource_config

- **Route**: `POST /#SelectAggregateResourceConfig`
- **Auth**: `sigv4`
- **Signature**: `def select_aggregate_resource_config(x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SelectAggregateResourceConfigErrorBody]`
- **Error**: `SelectAggregateResourceConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSelectAggregateResourceConfigOrStr` | `amazon_config/models/enums/x_amz_target_select_aggregate_resource_config.py` |
| `SelectAggregateResourceConfigErrorBody` | `amazon_config/errors/select_aggregate_resource_config_error.py` |

### client.aws_config.select_resource_config

- **Route**: `POST /#SelectResourceConfig`
- **Auth**: `sigv4`
- **Signature**: `def select_resource_config(x_amz_target: XAmzTargetSelectResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SelectResourceConfigErrorBody]`
- **Error**: `SelectResourceConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSelectResourceConfigOrStr` | `amazon_config/models/enums/x_amz_target_select_resource_config.py` |
| `SelectResourceConfigErrorBody` | `amazon_config/errors/select_resource_config_error.py` |

### client.aws_config.start_config_rules_evaluation

- **Route**: `POST /#StartConfigRulesEvaluation`
- **Auth**: `sigv4`
- **Signature**: `def start_config_rules_evaluation(x_amz_target: XAmzTargetStartConfigRulesEvaluationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartConfigRulesEvaluationErrorBody]`
- **Error**: `StartConfigRulesEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartConfigRulesEvaluationOrStr` | `amazon_config/models/enums/x_amz_target_start_config_rules_evaluation.py` |
| `StartConfigRulesEvaluationErrorBody` | `amazon_config/errors/start_config_rules_evaluation_error.py` |

### client.aws_config.start_configuration_recorder

- **Route**: `POST /#StartConfigurationRecorder`
- **Auth**: `sigv4`
- **Signature**: `def start_configuration_recorder(x_amz_target: XAmzTargetStartConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartConfigurationRecorderErrorBody]`
- **Error**: `StartConfigurationRecorderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartConfigurationRecorderOrStr` | `amazon_config/models/enums/x_amz_target_start_configuration_recorder.py` |
| `StartConfigurationRecorderErrorBody` | `amazon_config/errors/start_configuration_recorder_error.py` |

### client.aws_config.start_remediation_execution

- **Route**: `POST /#StartRemediationExecution`
- **Auth**: `sigv4`
- **Signature**: `def start_remediation_execution(x_amz_target: XAmzTargetStartRemediationExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartRemediationExecutionErrorBody]`
- **Error**: `StartRemediationExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartRemediationExecutionOrStr` | `amazon_config/models/enums/x_amz_target_start_remediation_execution.py` |
| `StartRemediationExecutionErrorBody` | `amazon_config/errors/start_remediation_execution_error.py` |

### client.aws_config.start_resource_evaluation

- **Route**: `POST /#StartResourceEvaluation`
- **Auth**: `sigv4`
- **Signature**: `def start_resource_evaluation(x_amz_target: XAmzTargetStartResourceEvaluationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartResourceEvaluationErrorBody]`
- **Error**: `StartResourceEvaluationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartResourceEvaluationOrStr` | `amazon_config/models/enums/x_amz_target_start_resource_evaluation.py` |
| `StartResourceEvaluationErrorBody` | `amazon_config/errors/start_resource_evaluation_error.py` |

### client.aws_config.stop_configuration_recorder

- **Route**: `POST /#StopConfigurationRecorder`
- **Auth**: `sigv4`
- **Signature**: `def stop_configuration_recorder(x_amz_target: XAmzTargetStopConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopConfigurationRecorderErrorBody]`
- **Error**: `StopConfigurationRecorderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopConfigurationRecorderOrStr` | `amazon_config/models/enums/x_amz_target_stop_configuration_recorder.py` |
| `StopConfigurationRecorderErrorBody` | `amazon_config/errors/stop_configuration_recorder_error.py` |

### client.aws_config.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_config/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_config/errors/tag_resource_error.py` |

### client.aws_config.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_config/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_config/errors/untag_resource_error.py` |

