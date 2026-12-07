# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonConfigClient](amazon_config/client.py)

## AwsConfig

> Source: [AwsConfig](amazon_config/apis/aws_config.py)

<details>
<summary><code>def batch_get_aggregate_resource_config(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetAggregateResourceConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current configuration items for resources that are present in your Config aggregator. The operation also returns a list of resources that are not processed in the current request. If there are no unprocessed resources, the operation returns an empty unprocessedResourceIdentifiers list. The API does not return results for deleted resources. The API does not return tags and relationships.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.batch_get_aggregate_resource_config(
    XAmzTarget.STARLING_DOVE_SERVICE_BATCH_GET_AGGREGATE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetAggregateResourceConfigErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.batch_get_aggregate_resource_config(
    XAmzTarget.STARLING_DOVE_SERVICE_BATCH_GET_AGGREGATE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetAggregateResourceConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_config/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [BatchGetAggregateResourceConfigErrorBody](amazon_config/errors/batch_get_aggregate_resource_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetAggregateResourceConfigErrorBody](amazon_config/errors/batch_get_aggregate_resource_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_resource_config(x_amz_target: XAmzTargetBatchGetResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, BatchGetResourceConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the BaseConfigurationItem for one or more requested resources. The operation also returns a list of resources that are not processed in the current request. If there are no unprocessed resources, the operation returns an empty unprocessedResourceKeys list. The API does not return results for deleted resources. The API does not return any tags for the requested resources. This information is filtered out of the supplementaryConfiguration section of the API response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.batch_get_resource_config(
    XAmzTargetBatchGetResourceConfig.STARLING_DOVE_SERVICE_BATCH_GET_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetResourceConfigErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.batch_get_resource_config(
    XAmzTargetBatchGetResourceConfig.STARLING_DOVE_SERVICE_BATCH_GET_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetResourceConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchGetResourceConfigOrStr](amazon_config/models/enums/x_amz_target_batch_get_resource_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [BatchGetResourceConfigErrorBody](amazon_config/errors/batch_get_resource_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[BatchGetResourceConfigErrorBody](amazon_config/errors/batch_get_resource_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_aggregation_authorization(x_amz_target: XAmzTargetDeleteAggregationAuthorizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteAggregationAuthorizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the authorization granted to the specified configuration aggregator account in a specified region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_aggregation_authorization(
    XAmzTargetDeleteAggregationAuthorization.STARLING_DOVE_SERVICE_DELETE_AGGREGATION_AUTHORIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAggregationAuthorizationErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_aggregation_authorization(
    XAmzTargetDeleteAggregationAuthorization.STARLING_DOVE_SERVICE_DELETE_AGGREGATION_AUTHORIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAggregationAuthorizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAggregationAuthorizationOrStr](amazon_config/models/enums/x_amz_target_delete_aggregation_authorization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteAggregationAuthorizationErrorBody](amazon_config/errors/delete_aggregation_authorization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteAggregationAuthorizationErrorBody](amazon_config/errors/delete_aggregation_authorization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_config_rule(x_amz_target: XAmzTargetDeleteConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteConfigRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified Config rule and all of its evaluation results. Config sets the state of a rule to DELETING until the deletion is complete. You cannot update a rule while it is in this state. If you make a PutConfigRule or DeleteConfigRule request for the rule, you will receive a ResourceInUseException. You can check the state of a rule by using the DescribeConfigRules request. Recommendation: Consider excluding the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will not be recorde

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_config_rule(
    XAmzTargetDeleteConfigRule.STARLING_DOVE_SERVICE_DELETE_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfigRuleErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_config_rule(
    XAmzTargetDeleteConfigRule.STARLING_DOVE_SERVICE_DELETE_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfigRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteConfigRuleOrStr](amazon_config/models/enums/x_amz_target_delete_config_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteConfigRuleErrorBody](amazon_config/errors/delete_config_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteConfigRuleErrorBody](amazon_config/errors/delete_config_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_configuration_aggregator(x_amz_target: XAmzTargetDeleteConfigurationAggregatorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteConfigurationAggregatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified configuration aggregator and the aggregated data associated with the aggregator.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_configuration_aggregator(
    XAmzTargetDeleteConfigurationAggregator.STARLING_DOVE_SERVICE_DELETE_CONFIGURATION_AGGREGATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfigurationAggregatorErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_configuration_aggregator(
    XAmzTargetDeleteConfigurationAggregator.STARLING_DOVE_SERVICE_DELETE_CONFIGURATION_AGGREGATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfigurationAggregatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteConfigurationAggregatorOrStr](amazon_config/models/enums/x_amz_target_delete_configuration_aggregator.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteConfigurationAggregatorErrorBody](amazon_config/errors/delete_configuration_aggregator_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteConfigurationAggregatorErrorBody](amazon_config/errors/delete_configuration_aggregator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_configuration_recorder(x_amz_target: XAmzTargetDeleteConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteConfigurationRecorderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the customer managed configuration recorder. This operation does not delete the configuration information that was previously recorded. You will be able to access the previously recorded information by using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config console until you have created a new customer managed configuration recorder.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_configuration_recorder(
    XAmzTargetDeleteConfigurationRecorder.STARLING_DOVE_SERVICE_DELETE_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfigurationRecorderErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_configuration_recorder(
    XAmzTargetDeleteConfigurationRecorder.STARLING_DOVE_SERVICE_DELETE_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConfigurationRecorderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteConfigurationRecorderOrStr](amazon_config/models/enums/x_amz_target_delete_configuration_recorder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteConfigurationRecorderErrorBody](amazon_config/errors/delete_configuration_recorder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteConfigurationRecorderErrorBody](amazon_config/errors/delete_configuration_recorder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_conformance_pack(x_amz_target: XAmzTargetDeleteConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteConformancePackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified conformance pack and all the Config rules, remediation actions, and all evaluation results within that conformance pack. Config sets the conformance pack to DELETE_IN_PROGRESS until the deletion is complete. You cannot update a conformance pack while it is in this state. Recommendation: Consider excluding the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will not be recorded in the associated resource’s history.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_conformance_pack(
    XAmzTargetDeleteConformancePack.STARLING_DOVE_SERVICE_DELETE_CONFORMANCE_PACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConformancePackErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_conformance_pack(
    XAmzTargetDeleteConformancePack.STARLING_DOVE_SERVICE_DELETE_CONFORMANCE_PACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConformancePackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteConformancePackOrStr](amazon_config/models/enums/x_amz_target_delete_conformance_pack.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteConformancePackErrorBody](amazon_config/errors/delete_conformance_pack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteConformancePackErrorBody](amazon_config/errors/delete_conformance_pack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_delivery_channel(x_amz_target: XAmzTargetDeleteDeliveryChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDeliveryChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the delivery channel. Before you can delete the delivery channel, you must stop the customer managed configuration recorder. You can use the StopConfigurationRecorder operation to stop the customer managed configuration recorder.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_delivery_channel(
    XAmzTargetDeleteDeliveryChannel.STARLING_DOVE_SERVICE_DELETE_DELIVERY_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryChannelErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_delivery_channel(
    XAmzTargetDeleteDeliveryChannel.STARLING_DOVE_SERVICE_DELETE_DELIVERY_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeliveryChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteDeliveryChannelOrStr](amazon_config/models/enums/x_amz_target_delete_delivery_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteDeliveryChannelErrorBody](amazon_config/errors/delete_delivery_channel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDeliveryChannelErrorBody](amazon_config/errors/delete_delivery_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_evaluation_results(x_amz_target: XAmzTargetDeleteEvaluationResultsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEvaluationResultsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the evaluation results for the specified Config rule. You can specify one Config rule per request. After you delete the evaluation results, you can call the StartConfigRulesEvaluation API to start evaluating your Amazon Web Services resources against the rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_evaluation_results(
    XAmzTargetDeleteEvaluationResults.STARLING_DOVE_SERVICE_DELETE_EVALUATION_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEvaluationResultsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_evaluation_results(
    XAmzTargetDeleteEvaluationResults.STARLING_DOVE_SERVICE_DELETE_EVALUATION_RESULTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEvaluationResultsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteEvaluationResultsOrStr](amazon_config/models/enums/x_amz_target_delete_evaluation_results.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteEvaluationResultsErrorBody](amazon_config/errors/delete_evaluation_results_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEvaluationResultsErrorBody](amazon_config/errors/delete_evaluation_results_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_organization_config_rule(x_amz_target: XAmzTargetDeleteOrganizationConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteOrganizationConfigRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified organization Config rule and all of its evaluation results from all member accounts in that organization. Only a management account and a delegated administrator account can delete an organization Config rule. When calling this API with a delegated administrator, you must ensure Organizations ListDelegatedAdministrator permissions are added. Config sets the state of a rule to DELETE_IN_PROGRESS until the deletion is complete. You cannot update a rule while it is in this state. Recommendation: Consider excluding the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to complete

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_organization_config_rule(
    XAmzTargetDeleteOrganizationConfigRule.STARLING_DOVE_SERVICE_DELETE_ORGANIZATION_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOrganizationConfigRuleErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_organization_config_rule(
    XAmzTargetDeleteOrganizationConfigRule.STARLING_DOVE_SERVICE_DELETE_ORGANIZATION_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOrganizationConfigRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteOrganizationConfigRuleOrStr](amazon_config/models/enums/x_amz_target_delete_organization_config_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteOrganizationConfigRuleErrorBody](amazon_config/errors/delete_organization_config_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteOrganizationConfigRuleErrorBody](amazon_config/errors/delete_organization_config_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_organization_conformance_pack(x_amz_target: XAmzTargetDeleteOrganizationConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteOrganizationConformancePackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified organization conformance pack and all of the Config rules and remediation actions from all member accounts in that organization. Only a management account or a delegated administrator account can delete an organization conformance pack. When calling this API with a delegated administrator, you must ensure Organizations ListDelegatedAdministrator permissions are added. Config sets the state of a conformance pack to DELETE_IN_PROGRESS until the deletion is complete. You cannot update a conformance pack while it is in this state. Recommendation: Consider excluding the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules have been deleted. However, since deleting rules is an asynchronous

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_organization_conformance_pack(
    XAmzTargetDeleteOrganizationConformancePack.STARLING_DOVE_SERVICE_DELETE_ORGANIZATION_CONFORMANCE_PACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOrganizationConformancePackErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_organization_conformance_pack(
    XAmzTargetDeleteOrganizationConformancePack.STARLING_DOVE_SERVICE_DELETE_ORGANIZATION_CONFORMANCE_PACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteOrganizationConformancePackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteOrganizationConformancePackOrStr](amazon_config/models/enums/x_amz_target_delete_organization_conformance_pack.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteOrganizationConformancePackErrorBody](amazon_config/errors/delete_organization_conformance_pack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteOrganizationConformancePackErrorBody](amazon_config/errors/delete_organization_conformance_pack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pending_aggregation_request(x_amz_target: XAmzTargetDeletePendingAggregationRequestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePendingAggregationRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes pending authorization requests for a specified aggregator account in a specified region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_pending_aggregation_request(
    XAmzTargetDeletePendingAggregationRequest.STARLING_DOVE_SERVICE_DELETE_PENDING_AGGREGATION_REQUEST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePendingAggregationRequestErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_pending_aggregation_request(
    XAmzTargetDeletePendingAggregationRequest.STARLING_DOVE_SERVICE_DELETE_PENDING_AGGREGATION_REQUEST
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePendingAggregationRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePendingAggregationRequestOrStr](amazon_config/models/enums/x_amz_target_delete_pending_aggregation_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeletePendingAggregationRequestErrorBody](amazon_config/errors/delete_pending_aggregation_request_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePendingAggregationRequestErrorBody](amazon_config/errors/delete_pending_aggregation_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_remediation_configuration(x_amz_target: XAmzTargetDeleteRemediationConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRemediationConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the remediation configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_remediation_configuration(
    XAmzTargetDeleteRemediationConfiguration.STARLING_DOVE_SERVICE_DELETE_REMEDIATION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRemediationConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_remediation_configuration(
    XAmzTargetDeleteRemediationConfiguration.STARLING_DOVE_SERVICE_DELETE_REMEDIATION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRemediationConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRemediationConfigurationOrStr](amazon_config/models/enums/x_amz_target_delete_remediation_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteRemediationConfigurationErrorBody](amazon_config/errors/delete_remediation_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRemediationConfigurationErrorBody](amazon_config/errors/delete_remediation_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_remediation_exceptions(x_amz_target: XAmzTargetDeleteRemediationExceptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRemediationExceptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes one or more remediation exceptions mentioned in the resource keys. Config generates a remediation exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions blocks auto-remediation until the exception is cleared.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_remediation_exceptions(
    XAmzTargetDeleteRemediationExceptions.STARLING_DOVE_SERVICE_DELETE_REMEDIATION_EXCEPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRemediationExceptionsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_remediation_exceptions(
    XAmzTargetDeleteRemediationExceptions.STARLING_DOVE_SERVICE_DELETE_REMEDIATION_EXCEPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRemediationExceptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRemediationExceptionsOrStr](amazon_config/models/enums/x_amz_target_delete_remediation_exceptions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteRemediationExceptionsErrorBody](amazon_config/errors/delete_remediation_exceptions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRemediationExceptionsErrorBody](amazon_config/errors/delete_remediation_exceptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resource_config(x_amz_target: XAmzTargetDeleteResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourceConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Records the configuration state for a custom resource that has been deleted. This API records a new ConfigurationItem with a ResourceDeleted status. You can retrieve the ConfigurationItems recorded for this resource in your Config History.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_resource_config(
    XAmzTargetDeleteResourceConfig.STARLING_DOVE_SERVICE_DELETE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceConfigErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_resource_config(
    XAmzTargetDeleteResourceConfig.STARLING_DOVE_SERVICE_DELETE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteResourceConfigOrStr](amazon_config/models/enums/x_amz_target_delete_resource_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteResourceConfigErrorBody](amazon_config/errors/delete_resource_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourceConfigErrorBody](amazon_config/errors/delete_resource_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_retention_configuration(x_amz_target: XAmzTargetDeleteRetentionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteRetentionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the retention configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_retention_configuration(
    XAmzTargetDeleteRetentionConfiguration.STARLING_DOVE_SERVICE_DELETE_RETENTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRetentionConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_retention_configuration(
    XAmzTargetDeleteRetentionConfiguration.STARLING_DOVE_SERVICE_DELETE_RETENTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRetentionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRetentionConfigurationOrStr](amazon_config/models/enums/x_amz_target_delete_retention_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteRetentionConfigurationErrorBody](amazon_config/errors/delete_retention_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteRetentionConfigurationErrorBody](amazon_config/errors/delete_retention_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stored_query(x_amz_target: XAmzTargetDeleteStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteStoredQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the stored query for a single Amazon Web Services account and a single Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.delete_stored_query(
    XAmzTargetDeleteStoredQuery.STARLING_DOVE_SERVICE_DELETE_STORED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStoredQueryErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.delete_stored_query(
    XAmzTargetDeleteStoredQuery.STARLING_DOVE_SERVICE_DELETE_STORED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteStoredQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteStoredQueryOrStr](amazon_config/models/enums/x_amz_target_delete_stored_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteStoredQueryErrorBody](amazon_config/errors/delete_stored_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteStoredQueryErrorBody](amazon_config/errors/delete_stored_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deliver_config_snapshot(x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeliverConfigSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Schedules delivery of a configuration snapshot to the Amazon S3 bucket in the specified delivery channel. After the delivery has started, Config sends the following notifications using an Amazon SNS topic that you have specified. Notification of the start of the delivery. Notification of the completion of the delivery, if the delivery was successfully completed. Notification of delivery failure, if the delivery failed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.deliver_config_snapshot(
    XAmzTargetDeliverConfigSnapshot.STARLING_DOVE_SERVICE_DELIVER_CONFIG_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeliverConfigSnapshotErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.deliver_config_snapshot(
    XAmzTargetDeliverConfigSnapshot.STARLING_DOVE_SERVICE_DELIVER_CONFIG_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeliverConfigSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeliverConfigSnapshotOrStr](amazon_config/models/enums/x_amz_target_deliver_config_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeliverConfigSnapshotErrorBody](amazon_config/errors/deliver_config_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeliverConfigSnapshotErrorBody](amazon_config/errors/deliver_config_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_aggregate_compliance_by_config_rules(x_amz_target: XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAggregateComplianceByConfigRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of compliant and noncompliant rules with the number of resources for compliant and noncompliant rules. Does not display rules that do not have compliance results. The results can return an empty result page, but if you have a nextToken, the results are displayed on the next page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_aggregate_compliance_by_config_rules(
    XAmzTargetDescribeAggregateComplianceByConfigRules.STARLING_DOVE_SERVICE_DESCRIBE_AGGREGATE_COMPLIANCE_BY_CONFIG_RULES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAggregateComplianceByConfigRulesErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_aggregate_compliance_by_config_rules(
    XAmzTargetDescribeAggregateComplianceByConfigRules.STARLING_DOVE_SERVICE_DESCRIBE_AGGREGATE_COMPLIANCE_BY_CONFIG_RULES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAggregateComplianceByConfigRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr](amazon_config/models/enums/x_amz_target_describe_aggregate_compliance_by_config_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeAggregateComplianceByConfigRulesErrorBody](amazon_config/errors/describe_aggregate_compliance_by_config_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAggregateComplianceByConfigRulesErrorBody](amazon_config/errors/describe_aggregate_compliance_by_config_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_aggregate_compliance_by_conformance_packs(x_amz_target: XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAggregateComplianceByConformancePacksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of the existing and deleted conformance packs and their associated compliance status with the count of compliant and noncompliant Config rules within each conformance pack. Also returns the total rule count which includes compliant rules, noncompliant rules, and rules that cannot be evaluated due to insufficient data. The results can return an empty result page, but if you have a nextToken, the results are displayed on the next page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_aggregate_compliance_by_conformance_packs(
    XAmzTargetDescribeAggregateComplianceByConformancePacks.STARLING_DOVE_SERVICE_DESCRIBE_AGGREGATE_COMPLIANCE_BY_CONFORMANCE_PACKS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAggregateComplianceByConformancePacksErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_aggregate_compliance_by_conformance_packs(
    XAmzTargetDescribeAggregateComplianceByConformancePacks.STARLING_DOVE_SERVICE_DESCRIBE_AGGREGATE_COMPLIANCE_BY_CONFORMANCE_PACKS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAggregateComplianceByConformancePacksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr](amazon_config/models/enums/x_amz_target_describe_aggregate_compliance_by_conformance_packs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeAggregateComplianceByConformancePacksErrorBody](amazon_config/errors/describe_aggregate_compliance_by_conformance_packs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAggregateComplianceByConformancePacksErrorBody](amazon_config/errors/describe_aggregate_compliance_by_conformance_packs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_aggregation_authorizations(x_amz_target: XAmzTargetDescribeAggregationAuthorizationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeAggregationAuthorizationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of authorizations granted to various aggregator accounts and regions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_aggregation_authorizations(
    XAmzTargetDescribeAggregationAuthorizations.STARLING_DOVE_SERVICE_DESCRIBE_AGGREGATION_AUTHORIZATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAggregationAuthorizationsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_aggregation_authorizations(
    XAmzTargetDescribeAggregationAuthorizations.STARLING_DOVE_SERVICE_DESCRIBE_AGGREGATION_AUTHORIZATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeAggregationAuthorizationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAggregationAuthorizationsOrStr](amazon_config/models/enums/x_amz_target_describe_aggregation_authorizations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeAggregationAuthorizationsErrorBody](amazon_config/errors/describe_aggregation_authorizations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeAggregationAuthorizationsErrorBody](amazon_config/errors/describe_aggregation_authorizations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_compliance_by_config_rule(x_amz_target: XAmzTargetDescribeComplianceByConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeComplianceByConfigRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Indicates whether the specified Config rules are compliant. If a rule is noncompliant, this operation returns the number of Amazon Web Services resources that do not comply with the rule. A rule is compliant if all of the evaluated resources comply with it. It is noncompliant if any of these resources do not comply. If Config has no current evaluation results for the rule, it returns INSUFFICIENT_DATA. This result might indicate one of the following conditions: Config has never invoked an evaluation for the rule. To check whether it has, use the DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime. The rule's Lambda function is failing to send evaluation results to Config. Verify that the role you assigned to your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom rule, verify that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda function has returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or removed from the rule's scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_compliance_by_config_rule(
    XAmzTargetDescribeComplianceByConfigRule.STARLING_DOVE_SERVICE_DESCRIBE_COMPLIANCE_BY_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComplianceByConfigRuleErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_compliance_by_config_rule(
    XAmzTargetDescribeComplianceByConfigRule.STARLING_DOVE_SERVICE_DESCRIBE_COMPLIANCE_BY_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComplianceByConfigRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeComplianceByConfigRuleOrStr](amazon_config/models/enums/x_amz_target_describe_compliance_by_config_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeComplianceByConfigRuleErrorBody](amazon_config/errors/describe_compliance_by_config_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeComplianceByConfigRuleErrorBody](amazon_config/errors/describe_compliance_by_config_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_compliance_by_resource(x_amz_target: XAmzTargetDescribeComplianceByResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeComplianceByResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Indicates whether the specified Amazon Web Services resources are compliant. If a resource is noncompliant, this operation returns the number of Config rules that the resource does not comply with. A resource is compliant if it complies with all the Config rules that evaluate it. It is noncompliant if it does not comply with one or more of these rules. If Config has no current evaluation results for the resource, it returns INSUFFICIENT_DATA. This result might indicate one of the following conditions about the rules that evaluate the resource: Config has never invoked an evaluation for the rule. To check whether it has, use the DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime. The rule's Lambda function is failing to send evaluation results to Config. Verify that the role that you assigned to your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom rule, verify that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda function has returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or removed from

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_compliance_by_resource(
    XAmzTargetDescribeComplianceByResource.STARLING_DOVE_SERVICE_DESCRIBE_COMPLIANCE_BY_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComplianceByResourceErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_compliance_by_resource(
    XAmzTargetDescribeComplianceByResource.STARLING_DOVE_SERVICE_DESCRIBE_COMPLIANCE_BY_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComplianceByResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeComplianceByResourceOrStr](amazon_config/models/enums/x_amz_target_describe_compliance_by_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeComplianceByResourceErrorBody](amazon_config/errors/describe_compliance_by_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeComplianceByResourceErrorBody](amazon_config/errors/describe_compliance_by_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_config_rule_evaluation_status(x_amz_target: XAmzTargetDescribeConfigRuleEvaluationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConfigRuleEvaluationStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns status information for each of your Config managed rules. The status includes information such as the last time Config invoked the rule, the last time Config failed to invoke the rule, and the related error for the last failure.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_config_rule_evaluation_status(
    XAmzTargetDescribeConfigRuleEvaluationStatus.STARLING_DOVE_SERVICE_DESCRIBE_CONFIG_RULE_EVALUATION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigRuleEvaluationStatusErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_config_rule_evaluation_status(
    XAmzTargetDescribeConfigRuleEvaluationStatus.STARLING_DOVE_SERVICE_DESCRIBE_CONFIG_RULE_EVALUATION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigRuleEvaluationStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConfigRuleEvaluationStatusOrStr](amazon_config/models/enums/x_amz_target_describe_config_rule_evaluation_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeConfigRuleEvaluationStatusErrorBody](amazon_config/errors/describe_config_rule_evaluation_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConfigRuleEvaluationStatusErrorBody](amazon_config/errors/describe_config_rule_evaluation_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_config_rules(x_amz_target: XAmzTargetDescribeConfigRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConfigRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about your Config rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_config_rules(
    XAmzTargetDescribeConfigRules.STARLING_DOVE_SERVICE_DESCRIBE_CONFIG_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigRulesErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_config_rules(
    XAmzTargetDescribeConfigRules.STARLING_DOVE_SERVICE_DESCRIBE_CONFIG_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConfigRulesOrStr](amazon_config/models/enums/x_amz_target_describe_config_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeConfigRulesErrorBody](amazon_config/errors/describe_config_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConfigRulesErrorBody](amazon_config/errors/describe_config_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_configuration_aggregator_sources_status(x_amz_target: XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConfigurationAggregatorSourcesStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns status information for sources within an aggregator. The status includes information about the last time Config verified authorization between the source account and an aggregator account. In case of a failure, the status contains the related error code or message.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_configuration_aggregator_sources_status(
    XAmzTargetDescribeConfigurationAggregatorSourcesStatus.STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_AGGREGATOR_SOURCES_STATUS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationAggregatorSourcesStatusErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_configuration_aggregator_sources_status(
    XAmzTargetDescribeConfigurationAggregatorSourcesStatus.STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_AGGREGATOR_SOURCES_STATUS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationAggregatorSourcesStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr](amazon_config/models/enums/x_amz_target_describe_configuration_aggregator_sources_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeConfigurationAggregatorSourcesStatusErrorBody](amazon_config/errors/describe_configuration_aggregator_sources_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConfigurationAggregatorSourcesStatusErrorBody](amazon_config/errors/describe_configuration_aggregator_sources_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_configuration_aggregators(x_amz_target: XAmzTargetDescribeConfigurationAggregatorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConfigurationAggregatorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of one or more configuration aggregators. If the configuration aggregator is not specified, this operation returns the details for all the configuration aggregators associated with the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_configuration_aggregators(
    XAmzTargetDescribeConfigurationAggregators.STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_AGGREGATORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationAggregatorsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_configuration_aggregators(
    XAmzTargetDescribeConfigurationAggregators.STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_AGGREGATORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationAggregatorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConfigurationAggregatorsOrStr](amazon_config/models/enums/x_amz_target_describe_configuration_aggregators.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeConfigurationAggregatorsErrorBody](amazon_config/errors/describe_configuration_aggregators_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConfigurationAggregatorsErrorBody](amazon_config/errors/describe_configuration_aggregators_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_configuration_recorder_status(x_amz_target: XAmzTargetDescribeConfigurationRecorderStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConfigurationRecorderStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current status of the configuration recorder you specify as well as the status of the last recording event for the configuration recorders. For a detailed status of recording events over time, add your Config events to Amazon CloudWatch metrics and use CloudWatch metrics. If a configuration recorder is not specified, this operation returns the status for the customer managed configuration recorder configured for the account, if applicable. When making a request to this operation, you can only specify one configuration recorder.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_configuration_recorder_status(
    XAmzTargetDescribeConfigurationRecorderStatus.STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_RECORDER_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationRecorderStatusErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_configuration_recorder_status(
    XAmzTargetDescribeConfigurationRecorderStatus.STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_RECORDER_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationRecorderStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConfigurationRecorderStatusOrStr](amazon_config/models/enums/x_amz_target_describe_configuration_recorder_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeConfigurationRecorderStatusErrorBody](amazon_config/errors/describe_configuration_recorder_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConfigurationRecorderStatusErrorBody](amazon_config/errors/describe_configuration_recorder_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_configuration_recorders(x_amz_target: XAmzTargetDescribeConfigurationRecordersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConfigurationRecordersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details for the configuration recorder you specify. If a configuration recorder is not specified, this operation returns details for the customer managed configuration recorder configured for the account, if applicable. When making a request to this operation, you can only specify one configuration recorder.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_configuration_recorders(
    XAmzTargetDescribeConfigurationRecorders.STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_RECORDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationRecordersErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_configuration_recorders(
    XAmzTargetDescribeConfigurationRecorders.STARLING_DOVE_SERVICE_DESCRIBE_CONFIGURATION_RECORDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConfigurationRecordersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConfigurationRecordersOrStr](amazon_config/models/enums/x_amz_target_describe_configuration_recorders.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeConfigurationRecordersErrorBody](amazon_config/errors/describe_configuration_recorders_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConfigurationRecordersErrorBody](amazon_config/errors/describe_configuration_recorders_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_conformance_pack_compliance(x_amz_target: XAmzTargetDescribeConformancePackComplianceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConformancePackComplianceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns compliance details for each rule in that conformance pack. You must provide exact rule names.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_conformance_pack_compliance(
    XAmzTargetDescribeConformancePackCompliance.STARLING_DOVE_SERVICE_DESCRIBE_CONFORMANCE_PACK_COMPLIANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConformancePackComplianceErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_conformance_pack_compliance(
    XAmzTargetDescribeConformancePackCompliance.STARLING_DOVE_SERVICE_DESCRIBE_CONFORMANCE_PACK_COMPLIANCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConformancePackComplianceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConformancePackComplianceOrStr](amazon_config/models/enums/x_amz_target_describe_conformance_pack_compliance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeConformancePackComplianceErrorBody](amazon_config/errors/describe_conformance_pack_compliance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConformancePackComplianceErrorBody](amazon_config/errors/describe_conformance_pack_compliance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_conformance_pack_status(x_amz_target: XAmzTargetDescribeConformancePackStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConformancePackStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides one or more conformance packs deployment status. If there are no conformance packs then you will see an empty result.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_conformance_pack_status(
    XAmzTargetDescribeConformancePackStatus.STARLING_DOVE_SERVICE_DESCRIBE_CONFORMANCE_PACK_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConformancePackStatusErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_conformance_pack_status(
    XAmzTargetDescribeConformancePackStatus.STARLING_DOVE_SERVICE_DESCRIBE_CONFORMANCE_PACK_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConformancePackStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConformancePackStatusOrStr](amazon_config/models/enums/x_amz_target_describe_conformance_pack_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeConformancePackStatusErrorBody](amazon_config/errors/describe_conformance_pack_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConformancePackStatusErrorBody](amazon_config/errors/describe_conformance_pack_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_conformance_packs(x_amz_target: XAmzTargetDescribeConformancePacksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeConformancePacksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of one or more conformance packs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_conformance_packs(
    XAmzTargetDescribeConformancePacks.STARLING_DOVE_SERVICE_DESCRIBE_CONFORMANCE_PACKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConformancePacksErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_conformance_packs(
    XAmzTargetDescribeConformancePacks.STARLING_DOVE_SERVICE_DESCRIBE_CONFORMANCE_PACKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeConformancePacksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeConformancePacksOrStr](amazon_config/models/enums/x_amz_target_describe_conformance_packs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeConformancePacksErrorBody](amazon_config/errors/describe_conformance_packs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeConformancePacksErrorBody](amazon_config/errors/describe_conformance_packs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_delivery_channel_status(x_amz_target: XAmzTargetDescribeDeliveryChannelStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDeliveryChannelStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current status of the specified delivery channel. If a delivery channel is not specified, this operation returns the current status of all delivery channels associated with the account. Currently, you can specify only one delivery channel per region in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_delivery_channel_status(
    XAmzTargetDescribeDeliveryChannelStatus.STARLING_DOVE_SERVICE_DESCRIBE_DELIVERY_CHANNEL_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveryChannelStatusErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_delivery_channel_status(
    XAmzTargetDescribeDeliveryChannelStatus.STARLING_DOVE_SERVICE_DESCRIBE_DELIVERY_CHANNEL_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveryChannelStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDeliveryChannelStatusOrStr](amazon_config/models/enums/x_amz_target_describe_delivery_channel_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeDeliveryChannelStatusErrorBody](amazon_config/errors/describe_delivery_channel_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDeliveryChannelStatusErrorBody](amazon_config/errors/describe_delivery_channel_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_delivery_channels(x_amz_target: XAmzTargetDescribeDeliveryChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDeliveryChannelsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about the specified delivery channel. If a delivery channel is not specified, this operation returns the details of all delivery channels associated with the account. Currently, you can specify only one delivery channel per region in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_delivery_channels(
    XAmzTargetDescribeDeliveryChannels.STARLING_DOVE_SERVICE_DESCRIBE_DELIVERY_CHANNELS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveryChannelsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_delivery_channels(
    XAmzTargetDescribeDeliveryChannels.STARLING_DOVE_SERVICE_DESCRIBE_DELIVERY_CHANNELS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDeliveryChannelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeDeliveryChannelsOrStr](amazon_config/models/enums/x_amz_target_describe_delivery_channels.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeDeliveryChannelsErrorBody](amazon_config/errors/describe_delivery_channels_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDeliveryChannelsErrorBody](amazon_config/errors/describe_delivery_channels_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_organization_config_rule_statuses(x_amz_target: XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeOrganizationConfigRuleStatusesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides organization Config rule deployment status for an organization. The status is not considered successful until organization Config rule is successfully deployed in all the member accounts with an exception of excluded accounts. When you specify the limit and the next token, you receive a paginated response. Limit and next token are not applicable if you specify organization Config rule names. It is only applicable, when you request all the organization Config rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_organization_config_rule_statuses(
    XAmzTargetDescribeOrganizationConfigRuleStatuses.STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFIG_RULE_STATUSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigRuleStatusesErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_organization_config_rule_statuses(
    XAmzTargetDescribeOrganizationConfigRuleStatuses.STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFIG_RULE_STATUSES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigRuleStatusesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr](amazon_config/models/enums/x_amz_target_describe_organization_config_rule_statuses.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeOrganizationConfigRuleStatusesErrorBody](amazon_config/errors/describe_organization_config_rule_statuses_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeOrganizationConfigRuleStatusesErrorBody](amazon_config/errors/describe_organization_config_rule_statuses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_organization_config_rules(x_amz_target: XAmzTargetDescribeOrganizationConfigRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeOrganizationConfigRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of organization Config rules. When you specify the limit and the next token, you receive a paginated response. Limit and next token are not applicable if you specify organization Config rule names. It is only applicable, when you request all the organization Config rules. For accounts within an organization If you deploy an organizational rule or conformance pack in an organization administrator account, and then establish a delegated administrator and deploy an organizational rule or conformance pack in the delegated administrator account, you won't be able to see the organizational rule or conformance pack in the organization administrator account from the delegated administrator account or see the organizational rule or conformance pack in the delegated administrator account from organization administrator account. The DescribeOrganizationConfigRules and DescribeOrganizationConformancePacks APIs can only see and interact with the organization-related resource that were deployed from within the account calling those APIs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_organization_config_rules(
    XAmzTargetDescribeOrganizationConfigRules.STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFIG_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigRulesErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_organization_config_rules(
    XAmzTargetDescribeOrganizationConfigRules.STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFIG_RULES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConfigRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeOrganizationConfigRulesOrStr](amazon_config/models/enums/x_amz_target_describe_organization_config_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeOrganizationConfigRulesErrorBody](amazon_config/errors/describe_organization_config_rules_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeOrganizationConfigRulesErrorBody](amazon_config/errors/describe_organization_config_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_organization_conformance_pack_statuses(x_amz_target: XAmzTargetDescribeOrganizationConformancePackStatusesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeOrganizationConformancePackStatusesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides organization conformance pack deployment status for an organization. The status is not considered successful until organization conformance pack is successfully deployed in all the member accounts with an exception of excluded accounts. When you specify the limit and the next token, you receive a paginated response. Limit and next token are not applicable if you specify organization conformance pack names. They are only applicable, when you request all the organization conformance packs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_organization_conformance_pack_statuses(
    XAmzTargetDescribeOrganizationConformancePackStatuses.STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFORMANCE_PACK_STATUSES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConformancePackStatusesErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_organization_conformance_pack_statuses(
    XAmzTargetDescribeOrganizationConformancePackStatuses.STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFORMANCE_PACK_STATUSES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConformancePackStatusesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeOrganizationConformancePackStatusesOrStr](amazon_config/models/enums/x_amz_target_describe_organization_conformance_pack_statuses.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeOrganizationConformancePackStatusesErrorBody](amazon_config/errors/describe_organization_conformance_pack_statuses_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeOrganizationConformancePackStatusesErrorBody](amazon_config/errors/describe_organization_conformance_pack_statuses_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_organization_conformance_packs(x_amz_target: XAmzTargetDescribeOrganizationConformancePacksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeOrganizationConformancePacksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of organization conformance packs. When you specify the limit and the next token, you receive a paginated response. Limit and next token are not applicable if you specify organization conformance packs names. They are only applicable, when you request all the organization conformance packs. For accounts within an organization If you deploy an organizational rule or conformance pack in an organization administrator account, and then establish a delegated administrator and deploy an organizational rule or conformance pack in the delegated administrator account, you won't be able to see the organizational rule or conformance pack in the organization administrator account from the delegated administrator account or see the organizational rule or conformance pack in the delegated administrator account from organization administrator account. The DescribeOrganizationConfigRules and DescribeOrganizationConformancePacks APIs can only see and interact with the organization-related resource that were deployed from within the account calling those APIs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_organization_conformance_packs(
    XAmzTargetDescribeOrganizationConformancePacks.STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFORMANCE_PACKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConformancePacksErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_organization_conformance_packs(
    XAmzTargetDescribeOrganizationConformancePacks.STARLING_DOVE_SERVICE_DESCRIBE_ORGANIZATION_CONFORMANCE_PACKS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeOrganizationConformancePacksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeOrganizationConformancePacksOrStr](amazon_config/models/enums/x_amz_target_describe_organization_conformance_packs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeOrganizationConformancePacksErrorBody](amazon_config/errors/describe_organization_conformance_packs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeOrganizationConformancePacksErrorBody](amazon_config/errors/describe_organization_conformance_packs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_pending_aggregation_requests(x_amz_target: XAmzTargetDescribePendingAggregationRequestsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribePendingAggregationRequestsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all pending aggregation requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_pending_aggregation_requests(
    XAmzTargetDescribePendingAggregationRequests.STARLING_DOVE_SERVICE_DESCRIBE_PENDING_AGGREGATION_REQUESTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePendingAggregationRequestsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_pending_aggregation_requests(
    XAmzTargetDescribePendingAggregationRequests.STARLING_DOVE_SERVICE_DESCRIBE_PENDING_AGGREGATION_REQUESTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePendingAggregationRequestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePendingAggregationRequestsOrStr](amazon_config/models/enums/x_amz_target_describe_pending_aggregation_requests.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribePendingAggregationRequestsErrorBody](amazon_config/errors/describe_pending_aggregation_requests_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribePendingAggregationRequestsErrorBody](amazon_config/errors/describe_pending_aggregation_requests_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_remediation_configurations(x_amz_target: XAmzTargetDescribeRemediationConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of one or more remediation configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_remediation_configurations(
    XAmzTargetDescribeRemediationConfigurations.STARLING_DOVE_SERVICE_DESCRIBE_REMEDIATION_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_remediation_configurations(
    XAmzTargetDescribeRemediationConfigurations.STARLING_DOVE_SERVICE_DESCRIBE_REMEDIATION_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRemediationConfigurationsOrStr](amazon_config/models/enums/x_amz_target_describe_remediation_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [RawError](amazon_config/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_config/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_remediation_exceptions(x_amz_target: XAmzTargetDescribeRemediationExceptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRemediationExceptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of one or more remediation exceptions. A detailed view of a remediation exception for a set of resources that includes an explanation of an exception and the time when the exception will be deleted. When you specify the limit and the next token, you receive a paginated response. Config generates a remediation exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions blocks auto-remediation until the exception is cleared. When you specify the limit and the next token, you receive a paginated response. Limit and next token are not applicable if you request resources in batch. It is only applicable, when you request all resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_remediation_exceptions(
    XAmzTargetDescribeRemediationExceptions.STARLING_DOVE_SERVICE_DESCRIBE_REMEDIATION_EXCEPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRemediationExceptionsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_remediation_exceptions(
    XAmzTargetDescribeRemediationExceptions.STARLING_DOVE_SERVICE_DESCRIBE_REMEDIATION_EXCEPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRemediationExceptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRemediationExceptionsOrStr](amazon_config/models/enums/x_amz_target_describe_remediation_exceptions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeRemediationExceptionsErrorBody](amazon_config/errors/describe_remediation_exceptions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRemediationExceptionsErrorBody](amazon_config/errors/describe_remediation_exceptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_remediation_execution_status(x_amz_target: XAmzTargetDescribeRemediationExecutionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRemediationExecutionStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a detailed view of a Remediation Execution for a set of resources including state, timestamps for when steps for the remediation execution occur, and any error messages for steps that have failed. When you specify the limit and the next token, you receive a paginated response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_remediation_execution_status(
    XAmzTargetDescribeRemediationExecutionStatus.STARLING_DOVE_SERVICE_DESCRIBE_REMEDIATION_EXECUTION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRemediationExecutionStatusErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_remediation_execution_status(
    XAmzTargetDescribeRemediationExecutionStatus.STARLING_DOVE_SERVICE_DESCRIBE_REMEDIATION_EXECUTION_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRemediationExecutionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRemediationExecutionStatusOrStr](amazon_config/models/enums/x_amz_target_describe_remediation_execution_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeRemediationExecutionStatusErrorBody](amazon_config/errors/describe_remediation_execution_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRemediationExecutionStatusErrorBody](amazon_config/errors/describe_remediation_execution_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_retention_configurations(x_amz_target: XAmzTargetDescribeRetentionConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRetentionConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of one or more retention configurations. If the retention configuration name is not specified, this operation returns the details for all the retention configurations for that account. Currently, Config supports only one retention configuration per region in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.describe_retention_configurations(
    XAmzTargetDescribeRetentionConfigurations.STARLING_DOVE_SERVICE_DESCRIBE_RETENTION_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRetentionConfigurationsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.describe_retention_configurations(
    XAmzTargetDescribeRetentionConfigurations.STARLING_DOVE_SERVICE_DESCRIBE_RETENTION_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRetentionConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRetentionConfigurationsOrStr](amazon_config/models/enums/x_amz_target_describe_retention_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DescribeRetentionConfigurationsErrorBody](amazon_config/errors/describe_retention_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRetentionConfigurationsErrorBody](amazon_config/errors/describe_retention_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_aggregate_compliance_details_by_config_rule(x_amz_target: XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAggregateComplianceDetailsByConfigRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the evaluation results for the specified Config rule for a specific resource in a rule. The results indicate which Amazon Web Services resources were evaluated by the rule, when each resource was last evaluated, and whether each resource complies with the rule. The results can return an empty result page. But if you have a nextToken, the results are displayed on the next page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_aggregate_compliance_details_by_config_rule(
    XAmzTargetGetAggregateComplianceDetailsByConfigRule.STARLING_DOVE_SERVICE_GET_AGGREGATE_COMPLIANCE_DETAILS_BY_CONFIG_RULE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateComplianceDetailsByConfigRuleErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_aggregate_compliance_details_by_config_rule(
    XAmzTargetGetAggregateComplianceDetailsByConfigRule.STARLING_DOVE_SERVICE_GET_AGGREGATE_COMPLIANCE_DETAILS_BY_CONFIG_RULE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateComplianceDetailsByConfigRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr](amazon_config/models/enums/x_amz_target_get_aggregate_compliance_details_by_config_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetAggregateComplianceDetailsByConfigRuleErrorBody](amazon_config/errors/get_aggregate_compliance_details_by_config_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAggregateComplianceDetailsByConfigRuleErrorBody](amazon_config/errors/get_aggregate_compliance_details_by_config_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_aggregate_config_rule_compliance_summary(x_amz_target: XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAggregateConfigRuleComplianceSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the number of compliant and noncompliant rules for one or more accounts and regions in an aggregator. The results can return an empty result page, but if you have a nextToken, the results are displayed on the next page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_aggregate_config_rule_compliance_summary(
    XAmzTargetGetAggregateConfigRuleComplianceSummary.STARLING_DOVE_SERVICE_GET_AGGREGATE_CONFIG_RULE_COMPLIANCE_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateConfigRuleComplianceSummaryErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_aggregate_config_rule_compliance_summary(
    XAmzTargetGetAggregateConfigRuleComplianceSummary.STARLING_DOVE_SERVICE_GET_AGGREGATE_CONFIG_RULE_COMPLIANCE_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateConfigRuleComplianceSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr](amazon_config/models/enums/x_amz_target_get_aggregate_config_rule_compliance_summary.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetAggregateConfigRuleComplianceSummaryErrorBody](amazon_config/errors/get_aggregate_config_rule_compliance_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAggregateConfigRuleComplianceSummaryErrorBody](amazon_config/errors/get_aggregate_config_rule_compliance_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_aggregate_conformance_pack_compliance_summary(x_amz_target: XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAggregateConformancePackComplianceSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the count of compliant and noncompliant conformance packs across all Amazon Web Services accounts and Amazon Web Services Regions in an aggregator. You can filter based on Amazon Web Services account ID or Amazon Web Services Region. The results can return an empty result page, but if you have a nextToken, the results are displayed on the next page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_aggregate_conformance_pack_compliance_summary(
    XAmzTargetGetAggregateConformancePackComplianceSummary.STARLING_DOVE_SERVICE_GET_AGGREGATE_CONFORMANCE_PACK_COMPLIANCE_SUMMARY,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateConformancePackComplianceSummaryErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_aggregate_conformance_pack_compliance_summary(
    XAmzTargetGetAggregateConformancePackComplianceSummary.STARLING_DOVE_SERVICE_GET_AGGREGATE_CONFORMANCE_PACK_COMPLIANCE_SUMMARY,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateConformancePackComplianceSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr](amazon_config/models/enums/x_amz_target_get_aggregate_conformance_pack_compliance_summary.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetAggregateConformancePackComplianceSummaryErrorBody](amazon_config/errors/get_aggregate_conformance_pack_compliance_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAggregateConformancePackComplianceSummaryErrorBody](amazon_config/errors/get_aggregate_conformance_pack_compliance_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_aggregate_discovered_resource_counts(x_amz_target: XAmzTargetGetAggregateDiscoveredResourceCountsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAggregateDiscoveredResourceCountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resource counts across accounts and regions that are present in your Config aggregator. You can request the resource counts by providing filters and GroupByKey. For example, if the input contains accountID 12345678910 and region us-east-1 in filters, the API returns the count of resources in account ID 12345678910 and region us-east-1. If the input contains ACCOUNT_ID as a GroupByKey, the API returns resource counts for all source accounts that are present in your aggregator.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_aggregate_discovered_resource_counts(
    XAmzTargetGetAggregateDiscoveredResourceCounts.STARLING_DOVE_SERVICE_GET_AGGREGATE_DISCOVERED_RESOURCE_COUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateDiscoveredResourceCountsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_aggregate_discovered_resource_counts(
    XAmzTargetGetAggregateDiscoveredResourceCounts.STARLING_DOVE_SERVICE_GET_AGGREGATE_DISCOVERED_RESOURCE_COUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateDiscoveredResourceCountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAggregateDiscoveredResourceCountsOrStr](amazon_config/models/enums/x_amz_target_get_aggregate_discovered_resource_counts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetAggregateDiscoveredResourceCountsErrorBody](amazon_config/errors/get_aggregate_discovered_resource_counts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAggregateDiscoveredResourceCountsErrorBody](amazon_config/errors/get_aggregate_discovered_resource_counts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_aggregate_resource_config(x_amz_target: XAmzTargetGetAggregateResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetAggregateResourceConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns configuration item that is aggregated for your specific resource in a specific source account and region. The API does not return results for deleted resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_aggregate_resource_config(
    XAmzTargetGetAggregateResourceConfig.STARLING_DOVE_SERVICE_GET_AGGREGATE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateResourceConfigErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_aggregate_resource_config(
    XAmzTargetGetAggregateResourceConfig.STARLING_DOVE_SERVICE_GET_AGGREGATE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAggregateResourceConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetAggregateResourceConfigOrStr](amazon_config/models/enums/x_amz_target_get_aggregate_resource_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetAggregateResourceConfigErrorBody](amazon_config/errors/get_aggregate_resource_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetAggregateResourceConfigErrorBody](amazon_config/errors/get_aggregate_resource_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_compliance_details_by_config_rule(x_amz_target: XAmzTargetGetComplianceDetailsByConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetComplianceDetailsByConfigRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the evaluation results for the specified Config rule. The results indicate which Amazon Web Services resources were evaluated by the rule, when each resource was last evaluated, and whether each resource complies with the rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_compliance_details_by_config_rule(
    XAmzTargetGetComplianceDetailsByConfigRule.STARLING_DOVE_SERVICE_GET_COMPLIANCE_DETAILS_BY_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceDetailsByConfigRuleErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_compliance_details_by_config_rule(
    XAmzTargetGetComplianceDetailsByConfigRule.STARLING_DOVE_SERVICE_GET_COMPLIANCE_DETAILS_BY_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceDetailsByConfigRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetComplianceDetailsByConfigRuleOrStr](amazon_config/models/enums/x_amz_target_get_compliance_details_by_config_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetComplianceDetailsByConfigRuleErrorBody](amazon_config/errors/get_compliance_details_by_config_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetComplianceDetailsByConfigRuleErrorBody](amazon_config/errors/get_compliance_details_by_config_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_compliance_details_by_resource(x_amz_target: XAmzTargetGetComplianceDetailsByResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetComplianceDetailsByResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the evaluation results for the specified Amazon Web Services resource. The results indicate which Config rules were used to evaluate the resource, when each rule was last invoked, and whether the resource complies with each rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_compliance_details_by_resource(
    XAmzTargetGetComplianceDetailsByResource.STARLING_DOVE_SERVICE_GET_COMPLIANCE_DETAILS_BY_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceDetailsByResourceErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_compliance_details_by_resource(
    XAmzTargetGetComplianceDetailsByResource.STARLING_DOVE_SERVICE_GET_COMPLIANCE_DETAILS_BY_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceDetailsByResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetComplianceDetailsByResourceOrStr](amazon_config/models/enums/x_amz_target_get_compliance_details_by_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetComplianceDetailsByResourceErrorBody](amazon_config/errors/get_compliance_details_by_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetComplianceDetailsByResourceErrorBody](amazon_config/errors/get_compliance_details_by_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_compliance_summary_by_config_rule(x_amz_target: XAmzTargetGetComplianceSummaryByConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the number of Config rules that are compliant and noncompliant, up to a maximum of 25 for each.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_compliance_summary_by_config_rule(
    XAmzTargetGetComplianceSummaryByConfigRule.STARLING_DOVE_SERVICE_GET_COMPLIANCE_SUMMARY_BY_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_compliance_summary_by_config_rule(
    XAmzTargetGetComplianceSummaryByConfigRule.STARLING_DOVE_SERVICE_GET_COMPLIANCE_SUMMARY_BY_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetComplianceSummaryByConfigRuleOrStr](amazon_config/models/enums/x_amz_target_get_compliance_summary_by_config_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [RawError](amazon_config/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_config/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_compliance_summary_by_resource_type(x_amz_target: XAmzTargetGetComplianceSummaryByResourceTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetComplianceSummaryByResourceTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the number of resources that are compliant and the number that are noncompliant. You can specify one or more resource types to get these numbers for each resource type. The maximum number returned is 100.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_compliance_summary_by_resource_type(
    XAmzTargetGetComplianceSummaryByResourceType.STARLING_DOVE_SERVICE_GET_COMPLIANCE_SUMMARY_BY_RESOURCE_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceSummaryByResourceTypeErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_compliance_summary_by_resource_type(
    XAmzTargetGetComplianceSummaryByResourceType.STARLING_DOVE_SERVICE_GET_COMPLIANCE_SUMMARY_BY_RESOURCE_TYPE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComplianceSummaryByResourceTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetComplianceSummaryByResourceTypeOrStr](amazon_config/models/enums/x_amz_target_get_compliance_summary_by_resource_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetComplianceSummaryByResourceTypeErrorBody](amazon_config/errors/get_compliance_summary_by_resource_type_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetComplianceSummaryByResourceTypeErrorBody](amazon_config/errors/get_compliance_summary_by_resource_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_conformance_pack_compliance_details(x_amz_target: XAmzTargetGetConformancePackComplianceDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetConformancePackComplianceDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns compliance details of a conformance pack for all Amazon Web Services resources that are monitered by conformance pack.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_conformance_pack_compliance_details(
    XAmzTargetGetConformancePackComplianceDetails.STARLING_DOVE_SERVICE_GET_CONFORMANCE_PACK_COMPLIANCE_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConformancePackComplianceDetailsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_conformance_pack_compliance_details(
    XAmzTargetGetConformancePackComplianceDetails.STARLING_DOVE_SERVICE_GET_CONFORMANCE_PACK_COMPLIANCE_DETAILS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConformancePackComplianceDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetConformancePackComplianceDetailsOrStr](amazon_config/models/enums/x_amz_target_get_conformance_pack_compliance_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetConformancePackComplianceDetailsErrorBody](amazon_config/errors/get_conformance_pack_compliance_details_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetConformancePackComplianceDetailsErrorBody](amazon_config/errors/get_conformance_pack_compliance_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_conformance_pack_compliance_summary(x_amz_target: XAmzTargetGetConformancePackComplianceSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetConformancePackComplianceSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns compliance details for the conformance pack based on the cumulative compliance results of all the rules in that conformance pack.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_conformance_pack_compliance_summary(
    XAmzTargetGetConformancePackComplianceSummary.STARLING_DOVE_SERVICE_GET_CONFORMANCE_PACK_COMPLIANCE_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConformancePackComplianceSummaryErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_conformance_pack_compliance_summary(
    XAmzTargetGetConformancePackComplianceSummary.STARLING_DOVE_SERVICE_GET_CONFORMANCE_PACK_COMPLIANCE_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConformancePackComplianceSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetConformancePackComplianceSummaryOrStr](amazon_config/models/enums/x_amz_target_get_conformance_pack_compliance_summary.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetConformancePackComplianceSummaryErrorBody](amazon_config/errors/get_conformance_pack_compliance_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetConformancePackComplianceSummaryErrorBody](amazon_config/errors/get_conformance_pack_compliance_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_custom_rule_policy(x_amz_target: XAmzTargetGetCustomRulePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCustomRulePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the policy definition containing the logic for your Config Custom Policy rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_custom_rule_policy(
    XAmzTargetGetCustomRulePolicy.STARLING_DOVE_SERVICE_GET_CUSTOM_RULE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomRulePolicyErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_custom_rule_policy(
    XAmzTargetGetCustomRulePolicy.STARLING_DOVE_SERVICE_GET_CUSTOM_RULE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCustomRulePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCustomRulePolicyOrStr](amazon_config/models/enums/x_amz_target_get_custom_rule_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetCustomRulePolicyErrorBody](amazon_config/errors/get_custom_rule_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCustomRulePolicyErrorBody](amazon_config/errors/get_custom_rule_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_discovered_resource_counts(x_amz_target: XAmzTargetGetDiscoveredResourceCountsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDiscoveredResourceCountsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resource types, the number of each resource type, and the total number of resources that Config is recording in this region for your Amazon Web Services account. Example Config is recording three resource types in the US East (Ohio) Region for your account: 25 EC2 instances, 20 IAM users, and 15 S3 buckets. You make a call to the GetDiscoveredResourceCounts action and specify that you want all resource types. Config returns the following: The resource types (EC2 instances, IAM users, and S3 buckets). The number of each resource type (25, 20, and 15). The total number of all resources (60). The response is paginated. By default, Config lists 100 ResourceCount objects on each page. You can customize this number with the limit parameter. The response includes a nextToken string. To get the next page of results, run the request again and specify the string for the nextToken parameter. If you make a call to the GetDiscoveredResourceCounts action, you might not immediately receive resource counts in the following situations: You are a new Config customer. You just enabled resource recording. It might take a few minutes for Config to record and count your resources. Wait a few

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_discovered_resource_counts(
    XAmzTargetGetDiscoveredResourceCounts.STARLING_DOVE_SERVICE_GET_DISCOVERED_RESOURCE_COUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiscoveredResourceCountsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_discovered_resource_counts(
    XAmzTargetGetDiscoveredResourceCounts.STARLING_DOVE_SERVICE_GET_DISCOVERED_RESOURCE_COUNTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDiscoveredResourceCountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDiscoveredResourceCountsOrStr](amazon_config/models/enums/x_amz_target_get_discovered_resource_counts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetDiscoveredResourceCountsErrorBody](amazon_config/errors/get_discovered_resource_counts_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDiscoveredResourceCountsErrorBody](amazon_config/errors/get_discovered_resource_counts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_organization_config_rule_detailed_status(x_amz_target: XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOrganizationConfigRuleDetailedStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed status for each member account within an organization for a given organization Config rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_organization_config_rule_detailed_status(
    XAmzTargetGetOrganizationConfigRuleDetailedStatus.STARLING_DOVE_SERVICE_GET_ORGANIZATION_CONFIG_RULE_DETAILED_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationConfigRuleDetailedStatusErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_organization_config_rule_detailed_status(
    XAmzTargetGetOrganizationConfigRuleDetailedStatus.STARLING_DOVE_SERVICE_GET_ORGANIZATION_CONFIG_RULE_DETAILED_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationConfigRuleDetailedStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr](amazon_config/models/enums/x_amz_target_get_organization_config_rule_detailed_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetOrganizationConfigRuleDetailedStatusErrorBody](amazon_config/errors/get_organization_config_rule_detailed_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOrganizationConfigRuleDetailedStatusErrorBody](amazon_config/errors/get_organization_config_rule_detailed_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_organization_conformance_pack_detailed_status(x_amz_target: XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOrganizationConformancePackDetailedStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed status for each member account within an organization for a given organization conformance pack.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_organization_conformance_pack_detailed_status(
    XAmzTargetGetOrganizationConformancePackDetailedStatus.STARLING_DOVE_SERVICE_GET_ORGANIZATION_CONFORMANCE_PACK_DETAILED_STATUS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationConformancePackDetailedStatusErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_organization_conformance_pack_detailed_status(
    XAmzTargetGetOrganizationConformancePackDetailedStatus.STARLING_DOVE_SERVICE_GET_ORGANIZATION_CONFORMANCE_PACK_DETAILED_STATUS,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationConformancePackDetailedStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr](amazon_config/models/enums/x_amz_target_get_organization_conformance_pack_detailed_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetOrganizationConformancePackDetailedStatusErrorBody](amazon_config/errors/get_organization_conformance_pack_detailed_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOrganizationConformancePackDetailedStatusErrorBody](amazon_config/errors/get_organization_conformance_pack_detailed_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_organization_custom_rule_policy(x_amz_target: XAmzTargetGetOrganizationCustomRulePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOrganizationCustomRulePolicyErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the policy definition containing the logic for your organization Config Custom Policy rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_organization_custom_rule_policy(
    XAmzTargetGetOrganizationCustomRulePolicy.STARLING_DOVE_SERVICE_GET_ORGANIZATION_CUSTOM_RULE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationCustomRulePolicyErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_organization_custom_rule_policy(
    XAmzTargetGetOrganizationCustomRulePolicy.STARLING_DOVE_SERVICE_GET_ORGANIZATION_CUSTOM_RULE_POLICY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOrganizationCustomRulePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOrganizationCustomRulePolicyOrStr](amazon_config/models/enums/x_amz_target_get_organization_custom_rule_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetOrganizationCustomRulePolicyErrorBody](amazon_config/errors/get_organization_custom_rule_policy_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOrganizationCustomRulePolicyErrorBody](amazon_config/errors/get_organization_custom_rule_policy_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_config_history(x_amz_target: XAmzTargetGetResourceConfigHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourceConfigHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For accurate reporting on the compliance status, you must record the AWS::Config::ResourceCompliance resource type. For more information, see Recording Amazon Web Services Resources in the Config Resources Developer Guide. Returns a list of configurations items (CIs) for the specified resource. Contents The list contains details about each state of the resource during the specified time interval. If you specified a retention period to retain your CIs between a minimum of 30 days and a maximum of 7 years (2557 days), Config returns the CIs for the specified retention period. Pagination The response is paginated. By default, Config returns a limit of 10 configuration items per page. You can customize this number with the limit parameter. The response includes a nextToken string. To get the next page of results, run the request again and specify the string for the nextToken parameter. Each call to the API is limited to span a duration of seven days. It is likely that the number of records returned is smaller than the specified limit. In such cases, you can make another call, using the nextToken.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_resource_config_history(
    XAmzTargetGetResourceConfigHistory.STARLING_DOVE_SERVICE_GET_RESOURCE_CONFIG_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceConfigHistoryErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_resource_config_history(
    XAmzTargetGetResourceConfigHistory.STARLING_DOVE_SERVICE_GET_RESOURCE_CONFIG_HISTORY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceConfigHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResourceConfigHistoryOrStr](amazon_config/models/enums/x_amz_target_get_resource_config_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetResourceConfigHistoryErrorBody](amazon_config/errors/get_resource_config_history_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourceConfigHistoryErrorBody](amazon_config/errors/get_resource_config_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_evaluation_summary(x_amz_target: XAmzTargetGetResourceEvaluationSummaryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetResourceEvaluationSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a summary of resource evaluation for the specified resource evaluation ID from the proactive rules that were run. The results indicate which evaluation context was used to evaluate the rules, which resource details were evaluated, the evaluation mode that was run, and whether the resource details comply with the configuration of the proactive rules. To see additional information about the evaluation result, such as which rule flagged a resource as NON_COMPLIANT, use the GetComplianceDetailsByResource API. For more information, see the Examples section.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_resource_evaluation_summary(
    XAmzTargetGetResourceEvaluationSummary.STARLING_DOVE_SERVICE_GET_RESOURCE_EVALUATION_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceEvaluationSummaryErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_resource_evaluation_summary(
    XAmzTargetGetResourceEvaluationSummary.STARLING_DOVE_SERVICE_GET_RESOURCE_EVALUATION_SUMMARY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceEvaluationSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetResourceEvaluationSummaryOrStr](amazon_config/models/enums/x_amz_target_get_resource_evaluation_summary.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetResourceEvaluationSummaryErrorBody](amazon_config/errors/get_resource_evaluation_summary_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetResourceEvaluationSummaryErrorBody](amazon_config/errors/get_resource_evaluation_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stored_query(x_amz_target: XAmzTargetGetStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetStoredQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of a specific stored query.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.get_stored_query(
    XAmzTargetGetStoredQuery.STARLING_DOVE_SERVICE_GET_STORED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStoredQueryErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.get_stored_query(
    XAmzTargetGetStoredQuery.STARLING_DOVE_SERVICE_GET_STORED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStoredQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetStoredQueryOrStr](amazon_config/models/enums/x_amz_target_get_stored_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetStoredQueryErrorBody](amazon_config/errors/get_stored_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetStoredQueryErrorBody](amazon_config/errors/get_stored_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_aggregate_discovered_resources(x_amz_target: XAmzTargetListAggregateDiscoveredResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListAggregateDiscoveredResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a resource type and returns a list of resource identifiers that are aggregated for a specific resource type across accounts and regions. A resource identifier includes the resource type, ID, (if available) the custom resource name, source account, and source region. You can narrow the results to include only resources that have specific resource IDs, or a resource name, or source account ID, or source region. For example, if the input consists of accountID 12345678910 and the region is us-east-1 for resource type AWS::EC2::Instance then the API returns all the EC2 instance identifiers of accountID 12345678910 and region us-east-1.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.list_aggregate_discovered_resources(
    XAmzTargetListAggregateDiscoveredResources.STARLING_DOVE_SERVICE_LIST_AGGREGATE_DISCOVERED_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAggregateDiscoveredResourcesErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.list_aggregate_discovered_resources(
    XAmzTargetListAggregateDiscoveredResources.STARLING_DOVE_SERVICE_LIST_AGGREGATE_DISCOVERED_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAggregateDiscoveredResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAggregateDiscoveredResourcesOrStr](amazon_config/models/enums/x_amz_target_list_aggregate_discovered_resources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [ListAggregateDiscoveredResourcesErrorBody](amazon_config/errors/list_aggregate_discovered_resources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListAggregateDiscoveredResourcesErrorBody](amazon_config/errors/list_aggregate_discovered_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_conformance_pack_compliance_scores(x_amz_target: XAmzTargetListConformancePackComplianceScoresOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListConformancePackComplianceScoresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of conformance pack compliance scores. A compliance score is the percentage of the number of compliant rule-resource combinations in a conformance pack compared to the number of total possible rule-resource combinations in the conformance pack. This metric provides you with a high-level view of the compliance state of your conformance packs. You can use it to identify, investigate, and understand the level of compliance in your conformance packs. Conformance packs with no evaluation results will have a compliance score of INSUFFICIENT_DATA.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.list_conformance_pack_compliance_scores(
    XAmzTargetListConformancePackComplianceScores.STARLING_DOVE_SERVICE_LIST_CONFORMANCE_PACK_COMPLIANCE_SCORES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConformancePackComplianceScoresErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.list_conformance_pack_compliance_scores(
    XAmzTargetListConformancePackComplianceScores.STARLING_DOVE_SERVICE_LIST_CONFORMANCE_PACK_COMPLIANCE_SCORES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConformancePackComplianceScoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListConformancePackComplianceScoresOrStr](amazon_config/models/enums/x_amz_target_list_conformance_pack_compliance_scores.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [ListConformancePackComplianceScoresErrorBody](amazon_config/errors/list_conformance_pack_compliance_scores_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListConformancePackComplianceScoresErrorBody](amazon_config/errors/list_conformance_pack_compliance_scores_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_discovered_resources(x_amz_target: XAmzTargetListDiscoveredResourcesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDiscoveredResourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of resource resource identifiers for the specified resource types for the resources of that type. A resource identifier includes the resource type, ID, and (if available) the custom resource name. The results consist of resources that Config has discovered, including those that Config is not currently recording. You can narrow the results to include only resources that have specific resource IDs or a resource name. You can specify either resource IDs or a resource name, but not both, in the same request. CloudFormation stack recording behavior in Config When a CloudFormation stack fails to create (for example, it enters the ROLLBACK_FAILED state), Config does not record a configuration item (CI) for that stack. Configuration items are only recorded for stacks that reach the following states: CREATE_COMPLETE UPDATE_COMPLETE UPDATE_ROLLBACK_COMPLETE UPDATE_ROLLBACK_FAILED DELETE_FAILED DELETE_COMPLETE Because no CI is created for a failed stack creation, you won't see configuration history for that stack in Config, even after the stack is deleted. This helps make sure that Config only tracks resources that were successfully provisioned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.list_discovered_resources(
    XAmzTargetListDiscoveredResources.STARLING_DOVE_SERVICE_LIST_DISCOVERED_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDiscoveredResourcesErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.list_discovered_resources(
    XAmzTargetListDiscoveredResources.STARLING_DOVE_SERVICE_LIST_DISCOVERED_RESOURCES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDiscoveredResourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDiscoveredResourcesOrStr](amazon_config/models/enums/x_amz_target_list_discovered_resources.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [ListDiscoveredResourcesErrorBody](amazon_config/errors/list_discovered_resources_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDiscoveredResourcesErrorBody](amazon_config/errors/list_discovered_resources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_evaluations(x_amz_target: XAmzTargetListResourceEvaluationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResourceEvaluationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of proactive resource evaluations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.list_resource_evaluations(
    XAmzTargetListResourceEvaluations.STARLING_DOVE_SERVICE_LIST_RESOURCE_EVALUATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceEvaluationsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.list_resource_evaluations(
    XAmzTargetListResourceEvaluations.STARLING_DOVE_SERVICE_LIST_RESOURCE_EVALUATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceEvaluationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListResourceEvaluationsOrStr](amazon_config/models/enums/x_amz_target_list_resource_evaluations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [ListResourceEvaluationsErrorBody](amazon_config/errors/list_resource_evaluations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResourceEvaluationsErrorBody](amazon_config/errors/list_resource_evaluations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_stored_queries(x_amz_target: XAmzTargetListStoredQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListStoredQueriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the stored queries for a single Amazon Web Services account and a single Amazon Web Services Region. The default is 100.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.list_stored_queries(
    XAmzTargetListStoredQueries.STARLING_DOVE_SERVICE_LIST_STORED_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStoredQueriesErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.list_stored_queries(
    XAmzTargetListStoredQueries.STARLING_DOVE_SERVICE_LIST_STORED_QUERIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListStoredQueriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListStoredQueriesOrStr](amazon_config/models/enums/x_amz_target_list_stored_queries.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [ListStoredQueriesErrorBody](amazon_config/errors/list_stored_queries_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListStoredQueriesErrorBody](amazon_config/errors/list_stored_queries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the tags for Config resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.STARLING_DOVE_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.STARLING_DOVE_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_config/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_config/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_config/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_aggregation_authorization(x_amz_target: XAmzTargetPutAggregationAuthorizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutAggregationAuthorizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Authorizes the aggregator account and region to collect data from the source account and region. Tags are added at creation and cannot be updated with this operation PutAggregationAuthorization is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already created. If a following request has different tags values, Config will ignore these differences and treat it as an idempotent request of the previous. In this case, tags will not be updated, even if they are different. Use TagResource and UntagResource to update tags after creation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_aggregation_authorization(
    XAmzTargetPutAggregationAuthorization.STARLING_DOVE_SERVICE_PUT_AGGREGATION_AUTHORIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAggregationAuthorizationErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_aggregation_authorization(
    XAmzTargetPutAggregationAuthorization.STARLING_DOVE_SERVICE_PUT_AGGREGATION_AUTHORIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutAggregationAuthorizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAggregationAuthorizationOrStr](amazon_config/models/enums/x_amz_target_put_aggregation_authorization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutAggregationAuthorizationErrorBody](amazon_config/errors/put_aggregation_authorization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutAggregationAuthorizationErrorBody](amazon_config/errors/put_aggregation_authorization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_config_rule(x_amz_target: XAmzTargetPutConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutConfigRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates an Config rule to evaluate if your Amazon Web Services resources comply with your desired configurations. For information on how many Config rules you can have per account, see Service Limits in the Config Developer Guide. There are two types of rules: Config Managed Rules and Config Custom Rules. You can use PutConfigRule to create both Config Managed Rules and Config Custom Rules. Config Managed Rules are predefined, customizable rules created by Config. For a list of managed rules, see List of Config Managed Rules. If you are adding an Config managed rule, you must specify the rule's identifier for the SourceIdentifier key. Config Custom Rules are rules that you create from scratch. There are two ways to create Config custom rules: with Lambda functions ( Lambda Developer Guide) and with Guard (Guard GitHub Repository), a policy-as-code language. Config custom rules created with Lambda are called Config Custom Lambda Rules and Config custom rules created with Guard are called Config Custom Policy Rules. If you are adding a new Config Custom Lambda rule, you first need to create an Lambda function that the rule invokes to evaluate your resources. When you use PutC

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_config_rule(
    XAmzTargetPutConfigRule.STARLING_DOVE_SERVICE_PUT_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConfigRuleErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_config_rule(
    XAmzTargetPutConfigRule.STARLING_DOVE_SERVICE_PUT_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConfigRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutConfigRuleOrStr](amazon_config/models/enums/x_amz_target_put_config_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutConfigRuleErrorBody](amazon_config/errors/put_config_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutConfigRuleErrorBody](amazon_config/errors/put_config_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_configuration_aggregator(x_amz_target: XAmzTargetPutConfigurationAggregatorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutConfigurationAggregatorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and updates the configuration aggregator with the selected source accounts and regions. The source account can be individual account(s) or an organization. accountIds that are passed will be replaced with existing accounts. If you want to add additional accounts into the aggregator, call DescribeConfigurationAggregators to get the previous accounts and then append new ones. Config should be enabled in source accounts and regions you want to aggregate. If your source type is an organization, you must be signed in to the management account or a registered delegated administrator and all the features must be enabled in your organization. If the caller is a management account, Config calls EnableAwsServiceAccess API to enable integration between Config and Organizations. If the caller is a registered delegated administrator, Config calls ListDelegatedAdministrators API to verify whether the caller is a valid delegated administrator. To register a delegated administrator, see Register a Delegated Administrator in the Config developer guide. Tags are added at creation and cannot be updated with this operation PutConfigurationAggregator is an idempotent API. Subsequent requests wo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_configuration_aggregator(
    XAmzTargetPutConfigurationAggregator.STARLING_DOVE_SERVICE_PUT_CONFIGURATION_AGGREGATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConfigurationAggregatorErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_configuration_aggregator(
    XAmzTargetPutConfigurationAggregator.STARLING_DOVE_SERVICE_PUT_CONFIGURATION_AGGREGATOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConfigurationAggregatorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutConfigurationAggregatorOrStr](amazon_config/models/enums/x_amz_target_put_configuration_aggregator.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutConfigurationAggregatorErrorBody](amazon_config/errors/put_configuration_aggregator_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutConfigurationAggregatorErrorBody](amazon_config/errors/put_configuration_aggregator_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_configuration_recorder(x_amz_target: XAmzTargetPutConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutConfigurationRecorderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates the customer managed configuration recorder. You can use this operation to create a new customer managed configuration recorder or to update the roleARN and the recordingGroup for an existing customer managed configuration recorder. To start the customer managed configuration recorder and begin recording configuration changes for the resource types you specify, use the StartConfigurationRecorder operation. For more information, see Working with the Configuration Recorder in the Config Developer Guide. One customer managed configuration recorder per account per Region You can create only one customer managed configuration recorder for each account for each Amazon Web Services Region. Default is to record all supported resource types, excluding the global IAM resource types If you have not specified values for the recordingGroup field, the default for the customer managed configuration recorder is to record all supported resource types, excluding the global IAM resource types: AWS::IAM::Group, AWS::IAM::Policy, AWS::IAM::Role, and AWS::IAM::User. Tags are added at creation and cannot be updated PutConfigurationRecorder is an idempotent API. Subsequent requests won’

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_configuration_recorder(
    XAmzTargetPutConfigurationRecorder.STARLING_DOVE_SERVICE_PUT_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConfigurationRecorderErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_configuration_recorder(
    XAmzTargetPutConfigurationRecorder.STARLING_DOVE_SERVICE_PUT_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConfigurationRecorderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutConfigurationRecorderOrStr](amazon_config/models/enums/x_amz_target_put_configuration_recorder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutConfigurationRecorderErrorBody](amazon_config/errors/put_configuration_recorder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutConfigurationRecorderErrorBody](amazon_config/errors/put_configuration_recorder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_conformance_pack(x_amz_target: XAmzTargetPutConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutConformancePackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a conformance pack. A conformance pack is a collection of Config rules that can be easily deployed in an account and a region and across an organization. For information on how many conformance packs you can have per account, see Service Limits in the Config Developer Guide. When you use PutConformancePack to deploy conformance packs in your account, the operation can create Config rules and remediation actions without requiring config:PutConfigRule or config:PutRemediationConfigurations permissions in your account IAM policies. This API uses the AWSServiceRoleForConfigConforms service-linked role in your account to create conformance pack resources. This service-linked role includes the permissions to create Config rules and remediation configurations, even if your account IAM policies explicitly deny these actions. This API creates a service-linked role AWSServiceRoleForConfigConforms in your account. The service-linked role is created only when the role does not exist in your account. You must specify only one of the follow parameters: TemplateS3Uri, TemplateBody or TemplateSSMDocumentDetails. Tags are added at creation and cannot be updated with this operatio

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_conformance_pack(
    XAmzTargetPutConformancePack.STARLING_DOVE_SERVICE_PUT_CONFORMANCE_PACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConformancePackErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_conformance_pack(
    XAmzTargetPutConformancePack.STARLING_DOVE_SERVICE_PUT_CONFORMANCE_PACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConformancePackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutConformancePackOrStr](amazon_config/models/enums/x_amz_target_put_conformance_pack.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutConformancePackErrorBody](amazon_config/errors/put_conformance_pack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutConformancePackErrorBody](amazon_config/errors/put_conformance_pack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_delivery_channel(x_amz_target: XAmzTargetPutDeliveryChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutDeliveryChannelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a delivery channel to deliver configuration information and other compliance information. You can use this operation to create a new delivery channel or to update the Amazon S3 bucket and the Amazon SNS topic of an existing delivery channel. For more information, see Working with the Delivery Channel in the Config Developer Guide. One delivery channel per account per Region You can have only one delivery channel for each account for each Amazon Web Services Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_delivery_channel(
    XAmzTargetPutDeliveryChannel.STARLING_DOVE_SERVICE_PUT_DELIVERY_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDeliveryChannelErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_delivery_channel(
    XAmzTargetPutDeliveryChannel.STARLING_DOVE_SERVICE_PUT_DELIVERY_CHANNEL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDeliveryChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutDeliveryChannelOrStr](amazon_config/models/enums/x_amz_target_put_delivery_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutDeliveryChannelErrorBody](amazon_config/errors/put_delivery_channel_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutDeliveryChannelErrorBody](amazon_config/errors/put_delivery_channel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_evaluations(x_amz_target: XAmzTargetPutEvaluationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutEvaluationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Used by an Lambda function to deliver evaluation results to Config. This operation is required in every Lambda function that is invoked by an Config rule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_evaluations(
    XAmzTargetPutEvaluations.STARLING_DOVE_SERVICE_PUT_EVALUATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEvaluationsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_evaluations(
    XAmzTargetPutEvaluations.STARLING_DOVE_SERVICE_PUT_EVALUATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEvaluationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutEvaluationsOrStr](amazon_config/models/enums/x_amz_target_put_evaluations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutEvaluationsErrorBody](amazon_config/errors/put_evaluations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutEvaluationsErrorBody](amazon_config/errors/put_evaluations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_external_evaluation(x_amz_target: XAmzTargetPutExternalEvaluationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutExternalEvaluationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add or updates the evaluations for process checks. This API checks if the rule is a process check when the name of the Config rule is provided.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_external_evaluation(
    XAmzTargetPutExternalEvaluation.STARLING_DOVE_SERVICE_PUT_EXTERNAL_EVALUATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutExternalEvaluationErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_external_evaluation(
    XAmzTargetPutExternalEvaluation.STARLING_DOVE_SERVICE_PUT_EXTERNAL_EVALUATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutExternalEvaluationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutExternalEvaluationOrStr](amazon_config/models/enums/x_amz_target_put_external_evaluation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutExternalEvaluationErrorBody](amazon_config/errors/put_external_evaluation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutExternalEvaluationErrorBody](amazon_config/errors/put_external_evaluation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_organization_config_rule(x_amz_target: XAmzTargetPutOrganizationConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutOrganizationConfigRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates an Config rule for your entire organization to evaluate if your Amazon Web Services resources comply with your desired configurations. For information on how many organization Config rules you can have per account, see Service Limits in the Config Developer Guide. Only a management account and a delegated administrator can create or update an organization Config rule. When calling this API with a delegated administrator, you must ensure Organizations ListDelegatedAdministrator permissions are added. An organization can have up to 3 delegated administrators. This API enables organization service access through the EnableAWSServiceAccess action and creates a service-linked role AWSServiceRoleForConfigMultiAccountSetup in the management or delegated administrator account of your organization. The service-linked role is created only when the role does not exist in the caller account. Config verifies the existence of role with GetRole action. To use this API with delegated administrator, register a delegated administrator by calling Amazon Web Services Organization register-delegated-administrator for config-multiaccountsetup.amazonaws.com. There are two types of rules:

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_organization_config_rule(
    XAmzTargetPutOrganizationConfigRule.STARLING_DOVE_SERVICE_PUT_ORGANIZATION_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutOrganizationConfigRuleErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_organization_config_rule(
    XAmzTargetPutOrganizationConfigRule.STARLING_DOVE_SERVICE_PUT_ORGANIZATION_CONFIG_RULE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutOrganizationConfigRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutOrganizationConfigRuleOrStr](amazon_config/models/enums/x_amz_target_put_organization_config_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutOrganizationConfigRuleErrorBody](amazon_config/errors/put_organization_config_rule_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutOrganizationConfigRuleErrorBody](amazon_config/errors/put_organization_config_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_organization_conformance_pack(x_amz_target: XAmzTargetPutOrganizationConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutOrganizationConformancePackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deploys conformance packs across member accounts in an Amazon Web Services Organization. For information on how many organization conformance packs and how many Config rules you can have per account, see Service Limits in the Config Developer Guide. Only a management account and a delegated administrator can call this API. When calling this API with a delegated administrator, you must ensure Organizations ListDelegatedAdministrator permissions are added. An organization can have up to 3 delegated administrators. When you use PutOrganizationConformancePack to deploy conformance packs across member accounts, the operation can create Config rules and remediation actions without requiring config:PutConfigRule or config:PutRemediationConfigurations permissions in member account IAM policies. This API uses the AWSServiceRoleForConfigConforms service-linked role in each member account to create conformance pack resources. This service-linked role includes the permissions to create Config rules and remediation configurations, even if member account IAM policies explicitly deny these actions. This API enables organization service access for config-multiaccountsetup.amazonaws.com through the

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_organization_conformance_pack(
    XAmzTargetPutOrganizationConformancePack.STARLING_DOVE_SERVICE_PUT_ORGANIZATION_CONFORMANCE_PACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutOrganizationConformancePackErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_organization_conformance_pack(
    XAmzTargetPutOrganizationConformancePack.STARLING_DOVE_SERVICE_PUT_ORGANIZATION_CONFORMANCE_PACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutOrganizationConformancePackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutOrganizationConformancePackOrStr](amazon_config/models/enums/x_amz_target_put_organization_conformance_pack.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutOrganizationConformancePackErrorBody](amazon_config/errors/put_organization_conformance_pack_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutOrganizationConformancePackErrorBody](amazon_config/errors/put_organization_conformance_pack_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_remediation_configurations(x_amz_target: XAmzTargetPutRemediationConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRemediationConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates the remediation configuration with a specific Config rule with the selected target or action. The API creates the RemediationConfiguration object for the Config rule. The Config rule must already exist for you to add a remediation configuration. The target (SSM document) must exist and have permissions to use the target. Be aware of backward incompatible changes If you make backward incompatible changes to the SSM document, you must call this again to ensure the remediations can run. This API does not support adding remediation configurations for service-linked Config Rules such as Organization Config rules, the rules deployed by conformance packs, and rules deployed by Amazon Web Services Security Hub. Required fields For manual remediation configuration, you need to provide a value for automationAssumeRole or use a value in the assumeRolefield to remediate your resources. The SSM automation document can use either as long as it maps to a valid parameter. However, for automatic remediation configuration, the only valid assumeRole field value is AutomationAssumeRole and you need to provide a value for AutomationAssumeRole to remediate your resources. Auto remediatio

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_remediation_configurations(
    XAmzTargetPutRemediationConfigurations.STARLING_DOVE_SERVICE_PUT_REMEDIATION_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRemediationConfigurationsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_remediation_configurations(
    XAmzTargetPutRemediationConfigurations.STARLING_DOVE_SERVICE_PUT_REMEDIATION_CONFIGURATIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRemediationConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRemediationConfigurationsOrStr](amazon_config/models/enums/x_amz_target_put_remediation_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutRemediationConfigurationsErrorBody](amazon_config/errors/put_remediation_configurations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRemediationConfigurationsErrorBody](amazon_config/errors/put_remediation_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_remediation_exceptions(x_amz_target: XAmzTargetPutRemediationExceptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRemediationExceptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A remediation exception is when a specified resource is no longer considered for auto-remediation. This API adds a new exception or updates an existing exception for a specified resource with a specified Config rule. Exceptions block auto remediation Config generates a remediation exception when a problem occurs running a remediation action for a specified resource. Remediation exceptions blocks auto-remediation until the exception is cleared. Manual remediation is recommended when placing an exception When placing an exception on an Amazon Web Services resource, it is recommended that remediation is set as manual remediation until the given Config rule for the specified resource evaluates the resource as NON_COMPLIANT. Once the resource has been evaluated as NON_COMPLIANT, you can add remediation exceptions and change the remediation type back from Manual to Auto if you want to use auto-remediation. Otherwise, using auto-remediation before a NON_COMPLIANT evaluation result can delete resources before the exception is applied. Exceptions can only be performed on non-compliant resources Placing an exception can only be performed on resources that are NON_COMPLIANT. If you use this A

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_remediation_exceptions(
    XAmzTargetPutRemediationExceptions.STARLING_DOVE_SERVICE_PUT_REMEDIATION_EXCEPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRemediationExceptionsErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_remediation_exceptions(
    XAmzTargetPutRemediationExceptions.STARLING_DOVE_SERVICE_PUT_REMEDIATION_EXCEPTIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRemediationExceptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRemediationExceptionsOrStr](amazon_config/models/enums/x_amz_target_put_remediation_exceptions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutRemediationExceptionsErrorBody](amazon_config/errors/put_remediation_exceptions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRemediationExceptionsErrorBody](amazon_config/errors/put_remediation_exceptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_resource_config(x_amz_target: XAmzTargetPutResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutResourceConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Records the configuration state for the resource provided in the request. The configuration state of a resource is represented in Config as Configuration Items. Once this API records the configuration item, you can retrieve the list of configuration items for the custom resource type using existing Config APIs. The custom resource type must be registered with CloudFormation. This API accepts the configuration item registered with CloudFormation. When you call this API, Config only stores configuration state of the resource provided in the request. This API does not change or remediate the configuration of the resource. Write-only schema properites are not recorded as part of the published configuration item.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_resource_config(
    XAmzTargetPutResourceConfig.STARLING_DOVE_SERVICE_PUT_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourceConfigErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_resource_config(
    XAmzTargetPutResourceConfig.STARLING_DOVE_SERVICE_PUT_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutResourceConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutResourceConfigOrStr](amazon_config/models/enums/x_amz_target_put_resource_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutResourceConfigErrorBody](amazon_config/errors/put_resource_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutResourceConfigErrorBody](amazon_config/errors/put_resource_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_retention_configuration(x_amz_target: XAmzTargetPutRetentionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutRetentionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and updates the retention configuration with details about retention period (number of days) that Config stores your historical information. The API creates the RetentionConfiguration object and names the object as default. When you have a RetentionConfiguration object named default, calling the API modifies the default object. Currently, Config supports only one retention configuration per region in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_retention_configuration(
    XAmzTargetPutRetentionConfiguration.STARLING_DOVE_SERVICE_PUT_RETENTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRetentionConfigurationErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_retention_configuration(
    XAmzTargetPutRetentionConfiguration.STARLING_DOVE_SERVICE_PUT_RETENTION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutRetentionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRetentionConfigurationOrStr](amazon_config/models/enums/x_amz_target_put_retention_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutRetentionConfigurationErrorBody](amazon_config/errors/put_retention_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutRetentionConfigurationErrorBody](amazon_config/errors/put_retention_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_stored_query(x_amz_target: XAmzTargetPutStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutStoredQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Saves a new query or updates an existing saved query. The QueryName must be unique for a single Amazon Web Services account and a single Amazon Web Services Region. You can create upto 300 queries in a single Amazon Web Services account and a single Amazon Web Services Region. Tags are added at creation and cannot be updated PutStoredQuery is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already created. If a following request has different tags values, Config will ignore these differences and treat it as an idempotent request of the previous. In this case, tags will not be updated, even if they are different.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.put_stored_query(
    XAmzTargetPutStoredQuery.STARLING_DOVE_SERVICE_PUT_STORED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutStoredQueryErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.put_stored_query(
    XAmzTargetPutStoredQuery.STARLING_DOVE_SERVICE_PUT_STORED_QUERY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutStoredQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutStoredQueryOrStr](amazon_config/models/enums/x_amz_target_put_stored_query.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutStoredQueryErrorBody](amazon_config/errors/put_stored_query_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutStoredQueryErrorBody](amazon_config/errors/put_stored_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def select_aggregate_resource_config(x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SelectAggregateResourceConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a structured query language (SQL) SELECT command and an aggregator to query configuration state of Amazon Web Services resources across multiple accounts and regions, performs the corresponding search, and returns resource configurations matching the properties. For more information about query components, see the Query Components section in the Config Developer Guide. If you run an aggregation query (i.e., using GROUP BY or using aggregate functions such as COUNT; e.g., SELECT resourceId, COUNT(*) WHERE resourceType = 'AWS::IAM::Role' GROUP BY resourceId) and do not specify the MaxResults or the Limit query parameters, the default page size is set to 500. If you run a non-aggregation query (i.e., not using GROUP BY or aggregate function; e.g., SELECT * WHERE resourceType = 'AWS::IAM::Role') and do not specify the MaxResults or the Limit query parameters, the default page size is set to 25.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.select_aggregate_resource_config(
    XAmzTargetSelectAggregateResourceConfig.STARLING_DOVE_SERVICE_SELECT_AGGREGATE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SelectAggregateResourceConfigErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.select_aggregate_resource_config(
    XAmzTargetSelectAggregateResourceConfig.STARLING_DOVE_SERVICE_SELECT_AGGREGATE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SelectAggregateResourceConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSelectAggregateResourceConfigOrStr](amazon_config/models/enums/x_amz_target_select_aggregate_resource_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [SelectAggregateResourceConfigErrorBody](amazon_config/errors/select_aggregate_resource_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SelectAggregateResourceConfigErrorBody](amazon_config/errors/select_aggregate_resource_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def select_resource_config(x_amz_target: XAmzTargetSelectResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SelectResourceConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a structured query language (SQL) SELECT command, performs the corresponding search, and returns resource configurations matching the properties. For more information about query components, see the Query Components section in the Config Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.select_resource_config(
    XAmzTargetSelectResourceConfig.STARLING_DOVE_SERVICE_SELECT_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SelectResourceConfigErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.select_resource_config(
    XAmzTargetSelectResourceConfig.STARLING_DOVE_SERVICE_SELECT_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SelectResourceConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSelectResourceConfigOrStr](amazon_config/models/enums/x_amz_target_select_resource_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [SelectResourceConfigErrorBody](amazon_config/errors/select_resource_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SelectResourceConfigErrorBody](amazon_config/errors/select_resource_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_config_rules_evaluation(x_amz_target: XAmzTargetStartConfigRulesEvaluationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartConfigRulesEvaluationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs an on-demand evaluation for the specified Config rules against the last known configuration state of the resources. Use StartConfigRulesEvaluation when you want to test that a rule you updated is working as expected. StartConfigRulesEvaluation does not re-record the latest configuration state for your resources. It re-runs an evaluation against the last known state of your resources. You can specify up to 25 Config rules per request. An existing StartConfigRulesEvaluation call for the specified rules must complete before you can call the API again. If you chose to have Config stream to an Amazon SNS topic, you will receive a ConfigRuleEvaluationStarted notification when the evaluation starts. You don't need to call the StartConfigRulesEvaluation API to run an evaluation for a new rule. When you create a rule, Config evaluates your resources against the rule automatically. The StartConfigRulesEvaluation API is useful if you want to run on-demand evaluations, such as the following example: You have a custom rule that evaluates your IAM resources every 24 hours. You update your Lambda function to add additional conditions to your rule. Instead of waiting for the next periodic eva

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.start_config_rules_evaluation(
    XAmzTargetStartConfigRulesEvaluation.STARLING_DOVE_SERVICE_START_CONFIG_RULES_EVALUATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartConfigRulesEvaluationErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.start_config_rules_evaluation(
    XAmzTargetStartConfigRulesEvaluation.STARLING_DOVE_SERVICE_START_CONFIG_RULES_EVALUATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartConfigRulesEvaluationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartConfigRulesEvaluationOrStr](amazon_config/models/enums/x_amz_target_start_config_rules_evaluation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [StartConfigRulesEvaluationErrorBody](amazon_config/errors/start_config_rules_evaluation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartConfigRulesEvaluationErrorBody](amazon_config/errors/start_config_rules_evaluation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_configuration_recorder(x_amz_target: XAmzTargetStartConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartConfigurationRecorderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the customer managed configuration recorder. The customer managed configuration recorder will begin recording configuration changes for the resource types you specify. You must have created a delivery channel to successfully start the customer managed configuration recorder. You can use the PutDeliveryChannel operation to create a delivery channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.start_configuration_recorder(
    XAmzTargetStartConfigurationRecorder.STARLING_DOVE_SERVICE_START_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartConfigurationRecorderErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.start_configuration_recorder(
    XAmzTargetStartConfigurationRecorder.STARLING_DOVE_SERVICE_START_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartConfigurationRecorderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartConfigurationRecorderOrStr](amazon_config/models/enums/x_amz_target_start_configuration_recorder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [StartConfigurationRecorderErrorBody](amazon_config/errors/start_configuration_recorder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartConfigurationRecorderErrorBody](amazon_config/errors/start_configuration_recorder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_remediation_execution(x_amz_target: XAmzTargetStartRemediationExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartRemediationExecutionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs an on-demand remediation for the specified Config rules against the last known remediation configuration. It runs an execution against the current state of your resources. Remediation execution is asynchronous. You can specify up to 100 resource keys per request. An existing StartRemediationExecution call for the specified resource keys must complete before you can call the API again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.start_remediation_execution(
    XAmzTargetStartRemediationExecution.STARLING_DOVE_SERVICE_START_REMEDIATION_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRemediationExecutionErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.start_remediation_execution(
    XAmzTargetStartRemediationExecution.STARLING_DOVE_SERVICE_START_REMEDIATION_EXECUTION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartRemediationExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartRemediationExecutionOrStr](amazon_config/models/enums/x_amz_target_start_remediation_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [StartRemediationExecutionErrorBody](amazon_config/errors/start_remediation_execution_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartRemediationExecutionErrorBody](amazon_config/errors/start_remediation_execution_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_resource_evaluation(x_amz_target: XAmzTargetStartResourceEvaluationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartResourceEvaluationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs an on-demand evaluation for the specified resource to determine whether the resource details will comply with configured Config rules. You can also use it for evaluation purposes. Config recommends using an evaluation context. It runs an execution against the resource details with all of the Config rules in your account that match with the specified proactive mode and resource type. Ensure you have the cloudformation:DescribeType role setup to validate the resource type schema. You can find the Resource type schema in "Amazon Web Services public extensions" within the CloudFormation registry or with the following CLI commmand: aws cloudformation describe-type --type-name "AWS::S3::Bucket" --type RESOURCE. For more information, see Managing extensions through the CloudFormation registry and Amazon Web Services resource and property types reference in the CloudFormation User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.start_resource_evaluation(
    XAmzTargetStartResourceEvaluation.STARLING_DOVE_SERVICE_START_RESOURCE_EVALUATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartResourceEvaluationErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.start_resource_evaluation(
    XAmzTargetStartResourceEvaluation.STARLING_DOVE_SERVICE_START_RESOURCE_EVALUATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartResourceEvaluationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartResourceEvaluationOrStr](amazon_config/models/enums/x_amz_target_start_resource_evaluation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [StartResourceEvaluationErrorBody](amazon_config/errors/start_resource_evaluation_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartResourceEvaluationErrorBody](amazon_config/errors/start_resource_evaluation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_configuration_recorder(x_amz_target: XAmzTargetStopConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopConfigurationRecorderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the customer managed configuration recorder. The customer managed configuration recorder will stop recording configuration changes for the resource types you have specified.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.stop_configuration_recorder(
    XAmzTargetStopConfigurationRecorder.STARLING_DOVE_SERVICE_STOP_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopConfigurationRecorderErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.stop_configuration_recorder(
    XAmzTargetStopConfigurationRecorder.STARLING_DOVE_SERVICE_STOP_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopConfigurationRecorderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopConfigurationRecorderOrStr](amazon_config/models/enums/x_amz_target_stop_configuration_recorder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [StopConfigurationRecorderErrorBody](amazon_config/errors/stop_configuration_recorder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopConfigurationRecorderErrorBody](amazon_config/errors/stop_configuration_recorder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the specified tags to a resource with the specified ResourceArn. If existing tags on a resource are not specified in the request parameters, they are not changed. If existing tags are specified, however, then their values will be updated. When a resource is deleted, the tags associated with that resource are deleted as well.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.tag_resource(XAmzTargetTagResource.STARLING_DOVE_SERVICE_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.tag_resource(
    XAmzTargetTagResource.STARLING_DOVE_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_config/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [TagResourceErrorBody](amazon_config/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_config/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes specified tags from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.aws_config.with_raw_response.untag_resource(
    XAmzTargetUntagResource.STARLING_DOVE_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.aws_config.with_raw_response.untag_resource(
    XAmzTargetUntagResource.STARLING_DOVE_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_config/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_config/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_config/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ConnectorApi

> Source: [ConnectorApi](amazon_config/apis/connector_api.py)

<details>
<summary><code>def delete_connector(x_amz_target: XAmzTargetAwsConfigConnectorApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteConnectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connector_api.with_raw_response.delete_connector(
    XAmzTargetAwsConfigConnectorApi.STARLING_DOVE_SERVICE_DELETE_CONNECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectorErrorBody
```

**Async**

```python
result = await async_client.connector_api.with_raw_response.delete_connector(
    XAmzTargetAwsConfigConnectorApi.STARLING_DOVE_SERVICE_DELETE_CONNECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsConfigConnectorApiOrStr](amazon_config/models/enums/x_amz_target_aws_config_connector_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteConnectorErrorBody](amazon_config/errors/delete_connector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteConnectorErrorBody](amazon_config/errors/delete_connector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connector(x_amz_target: XAmzTargetGetConnectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetConnectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of the specified connector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connector_api.with_raw_response.get_connector(
    XAmzTargetGetConnector.STARLING_DOVE_SERVICE_GET_CONNECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectorErrorBody
```

**Async**

```python
result = await async_client.connector_api.with_raw_response.get_connector(
    XAmzTargetGetConnector.STARLING_DOVE_SERVICE_GET_CONNECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetConnectorOrStr](amazon_config/models/enums/x_amz_target_get_connector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [GetConnectorErrorBody](amazon_config/errors/get_connector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetConnectorErrorBody](amazon_config/errors/get_connector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connectors(x_amz_target: XAmzTargetListConnectorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListConnectorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of connectors depending on the filters you specify.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connector_api.with_raw_response.list_connectors(
    XAmzTargetListConnectors.STARLING_DOVE_SERVICE_LIST_CONNECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorsErrorBody
```

**Async**

```python
result = await async_client.connector_api.with_raw_response.list_connectors(
    XAmzTargetListConnectors.STARLING_DOVE_SERVICE_LIST_CONNECTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListConnectorsOrStr](amazon_config/models/enums/x_amz_target_list_connectors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [ListConnectorsErrorBody](amazon_config/errors/list_connectors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListConnectorsErrorBody](amazon_config/errors/list_connectors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_connector(x_amz_target: XAmzTargetPutConnectorOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutConnectorErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a connector that specifies the connection between a third-party cloud service provider and Config. A connector is required to create a service-linked configuration recorder for a third-party cloud service provider using the PutThirdPartyServiceLinkedConfigurationRecorder operation. This API creates a service-linked role AWSServiceRoleForConfigThirdParty in your account. The service-linked role is created only when the role does not exist in your account. Connectors cannot be updated To update the connector configuration, you must delete all associated configuration recorders, delete the connector, and recreate it with the updated configuration. Tags are added at creation and cannot be updated with this operation Use TagResource and UntagResource to update tags after creation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connector_api.with_raw_response.put_connector(
    XAmzTargetPutConnector.STARLING_DOVE_SERVICE_PUT_CONNECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConnectorErrorBody
```

**Async**

```python
result = await async_client.connector_api.with_raw_response.put_connector(
    XAmzTargetPutConnector.STARLING_DOVE_SERVICE_PUT_CONNECTOR
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutConnectorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutConnectorOrStr](amazon_config/models/enums/x_amz_target_put_connector.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutConnectorErrorBody](amazon_config/errors/put_connector_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutConnectorErrorBody](amazon_config/errors/put_connector_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_config/apis/operations.py)

<details>
<summary><code>def associate_resource_types(x_amz_target: XAmzTargetAssociateResourceTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateResourceTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds all resource types specified in the ResourceTypes list to the RecordingGroup of specified configuration recorder and includes those resource types when recording. For this operation, the specified configuration recorder must use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_resource_types(
    XAmzTargetAssociateResourceTypes.STARLING_DOVE_SERVICE_ASSOCIATE_RESOURCE_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateResourceTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_resource_types(
    XAmzTargetAssociateResourceTypes.STARLING_DOVE_SERVICE_ASSOCIATE_RESOURCE_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateResourceTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateResourceTypesOrStr](amazon_config/models/enums/x_amz_target_associate_resource_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [AssociateResourceTypesErrorBody](amazon_config/errors/associate_resource_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateResourceTypesErrorBody](amazon_config/errors/associate_resource_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_service_linked_configuration_recorder(x_amz_target: XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteServiceLinkedConfigurationRecorderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing service-linked configuration recorder. This operation does not delete the configuration information that was previously recorded. You will be able to access the previously recorded information by using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config console until you have created a new service-linked configuration recorder for the same service. The recording scope determines if you receive configuration items The recording scope is set by the service that is linked to the configuration recorder and determines whether you receive configuration items (CIs) in the delivery channel. If the recording scope is internal, you will not receive CIs in the delivery channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_service_linked_configuration_recorder(
    XAmzTargetDeleteServiceLinkedConfigurationRecorder.STARLING_DOVE_SERVICE_DELETE_SERVICE_LINKED_CONFIGURATION_RECORDER,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceLinkedConfigurationRecorderErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_service_linked_configuration_recorder(
    XAmzTargetDeleteServiceLinkedConfigurationRecorder.STARLING_DOVE_SERVICE_DELETE_SERVICE_LINKED_CONFIGURATION_RECORDER,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteServiceLinkedConfigurationRecorderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr](amazon_config/models/enums/x_amz_target_delete_service_linked_configuration_recorder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeleteServiceLinkedConfigurationRecorderErrorBody](amazon_config/errors/delete_service_linked_configuration_recorder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteServiceLinkedConfigurationRecorderErrorBody](amazon_config/errors/delete_service_linked_configuration_recorder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deliver_config_snapshot2(x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeliverConfigSnapshot2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Schedules delivery of a configuration snapshot to the Amazon S3 bucket in the specified delivery channel. After the delivery has started, Config sends the following notifications using an Amazon SNS topic that you have specified. Notification of the start of the delivery. Notification of the completion of the delivery, if the delivery was successfully completed. Notification of delivery failure, if the delivery failed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.deliver_config_snapshot2(
    XAmzTargetDeliverConfigSnapshot.STARLING_DOVE_SERVICE_DELIVER_CONFIG_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeliverConfigSnapshot2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.deliver_config_snapshot2(
    XAmzTargetDeliverConfigSnapshot.STARLING_DOVE_SERVICE_DELIVER_CONFIG_SNAPSHOT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeliverConfigSnapshot2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeliverConfigSnapshotOrStr](amazon_config/models/enums/x_amz_target_deliver_config_snapshot.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DeliverConfigSnapshot2ErrorBody](amazon_config/errors/deliver_config_snapshot2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeliverConfigSnapshot2ErrorBody](amazon_config/errors/deliver_config_snapshot2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_resource_types(x_amz_target: XAmzTargetDisassociateResourceTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DisassociateResourceTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes all resource types specified in the ResourceTypes list from the RecordingGroup of configuration recorder and excludes these resource types when recording. For this operation, the configuration recorder must use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_resource_types(
    XAmzTargetDisassociateResourceTypes.STARLING_DOVE_SERVICE_DISASSOCIATE_RESOURCE_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateResourceTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_resource_types(
    XAmzTargetDisassociateResourceTypes.STARLING_DOVE_SERVICE_DISASSOCIATE_RESOURCE_TYPES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateResourceTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateResourceTypesOrStr](amazon_config/models/enums/x_amz_target_disassociate_resource_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [DisassociateResourceTypesErrorBody](amazon_config/errors/disassociate_resource_types_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DisassociateResourceTypesErrorBody](amazon_config/errors/disassociate_resource_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_configuration_recorders(x_amz_target: XAmzTargetListConfigurationRecordersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListConfigurationRecordersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of configuration recorders depending on the filters you specify.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_configuration_recorders(
    XAmzTargetListConfigurationRecorders.STARLING_DOVE_SERVICE_LIST_CONFIGURATION_RECORDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfigurationRecordersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_configuration_recorders(
    XAmzTargetListConfigurationRecorders.STARLING_DOVE_SERVICE_LIST_CONFIGURATION_RECORDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConfigurationRecordersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListConfigurationRecordersOrStr](amazon_config/models/enums/x_amz_target_list_configuration_recorders.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [ListConfigurationRecordersErrorBody](amazon_config/errors/list_configuration_recorders_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListConfigurationRecordersErrorBody](amazon_config/errors/list_configuration_recorders_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_service_linked_configuration_recorder(x_amz_target: XAmzTargetPutServiceLinkedConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutServiceLinkedConfigurationRecorderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a service-linked configuration recorder that is linked to a specific Amazon Web Services service based on the ServicePrincipal you specify. The configuration recorder's name, recordingGroup, recordingMode, and recordingScope is set by the service that is linked to the configuration recorder. For more information and a list of supported services/service principals, see Working with the Configuration Recorder in the Config Developer Guide. This API creates a service-linked role AWSServiceRoleForConfig in your account. The service-linked role is created only when the role does not exist in your account. The recording scope determines if you receive configuration items The recording scope is set by the service that is linked to the configuration recorder and determines whether you receive configuration items (CIs) in the delivery channel. If the recording scope is internal, you will not receive CIs in the delivery channel. Tags are added at creation and cannot be updated with this operation Use TagResource and UntagResource to update tags after creation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_service_linked_configuration_recorder(
    XAmzTargetPutServiceLinkedConfigurationRecorder.STARLING_DOVE_SERVICE_PUT_SERVICE_LINKED_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutServiceLinkedConfigurationRecorderErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_service_linked_configuration_recorder(
    XAmzTargetPutServiceLinkedConfigurationRecorder.STARLING_DOVE_SERVICE_PUT_SERVICE_LINKED_CONFIGURATION_RECORDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutServiceLinkedConfigurationRecorderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutServiceLinkedConfigurationRecorderOrStr](amazon_config/models/enums/x_amz_target_put_service_linked_configuration_recorder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutServiceLinkedConfigurationRecorderErrorBody](amazon_config/errors/put_service_linked_configuration_recorder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutServiceLinkedConfigurationRecorderErrorBody](amazon_config/errors/put_service_linked_configuration_recorder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_third_party_service_linked_configuration_recorder(x_amz_target: XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PutThirdPartyServiceLinkedConfigurationRecorderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a service-linked configuration recorder that is linked to a third-party cloud service provider based on the ConnectorArn you specify. The configuration recorder's name, recordingGroup, recordingMode, and recordingScope is set by the service that is linked to the configuration recorder. If a service-linked configuration recorder already exists for the specified service principal and connector, calling this operation again updates the ScopeConfiguration. This operation can only be called by the Amazon Web Services service linked to the configuration recorder Customers cannot call this operation directly. Only the linked Amazon Web Services service can create or update the service-linked configuration recorder. Tags are added at creation and cannot be updated with this operation Use TagResource and UntagResource to update tags after creation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.put_third_party_service_linked_configuration_recorder(
    XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorder.STARLING_DOVE_SERVICE_PUT_THIRD_PARTY_SERVICE_LINKED_CONFIGURATION_RECORDER,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutThirdPartyServiceLinkedConfigurationRecorderErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.put_third_party_service_linked_configuration_recorder(
    XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorder.STARLING_DOVE_SERVICE_PUT_THIRD_PARTY_SERVICE_LINKED_CONFIGURATION_RECORDER,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutThirdPartyServiceLinkedConfigurationRecorderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr](amazon_config/models/enums/x_amz_target_put_third_party_service_linked_configuration_recorder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [PutThirdPartyServiceLinkedConfigurationRecorderErrorBody](amazon_config/errors/put_third_party_service_linked_configuration_recorder_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PutThirdPartyServiceLinkedConfigurationRecorderErrorBody](amazon_config/errors/put_third_party_service_linked_configuration_recorder_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def select_aggregate_resource_config2(x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SelectAggregateResourceConfig2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a structured query language (SQL) SELECT command and an aggregator to query configuration state of Amazon Web Services resources across multiple accounts and regions, performs the corresponding search, and returns resource configurations matching the properties. For more information about query components, see the Query Components section in the Config Developer Guide. If you run an aggregation query (i.e., using GROUP BY or using aggregate functions such as COUNT; e.g., SELECT resourceId, COUNT(*) WHERE resourceType = 'AWS::IAM::Role' GROUP BY resourceId) and do not specify the MaxResults or the Limit query parameters, the default page size is set to 500. If you run a non-aggregation query (i.e., not using GROUP BY or aggregate function; e.g., SELECT * WHERE resourceType = 'AWS::IAM::Role') and do not specify the MaxResults or the Limit query parameters, the default page size is set to 25.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.select_aggregate_resource_config2(
    XAmzTargetSelectAggregateResourceConfig.STARLING_DOVE_SERVICE_SELECT_AGGREGATE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SelectAggregateResourceConfig2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.select_aggregate_resource_config2(
    XAmzTargetSelectAggregateResourceConfig.STARLING_DOVE_SERVICE_SELECT_AGGREGATE_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SelectAggregateResourceConfig2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSelectAggregateResourceConfigOrStr](amazon_config/models/enums/x_amz_target_select_aggregate_resource_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [SelectAggregateResourceConfig2ErrorBody](amazon_config/errors/select_aggregate_resource_config2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SelectAggregateResourceConfig2ErrorBody](amazon_config/errors/select_aggregate_resource_config2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def select_resource_config2(x_amz_target: XAmzTargetSelectResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SelectResourceConfig2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a structured query language (SQL) SELECT command, performs the corresponding search, and returns resource configurations matching the properties. For more information about query components, see the Query Components section in the Config Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.select_resource_config2(
    XAmzTargetSelectResourceConfig.STARLING_DOVE_SERVICE_SELECT_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SelectResourceConfig2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.select_resource_config2(
    XAmzTargetSelectResourceConfig.STARLING_DOVE_SERVICE_SELECT_RESOURCE_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SelectResourceConfig2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSelectResourceConfigOrStr](amazon_config/models/enums/x_amz_target_select_resource_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_config/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_config/core/results.py)&#91;None, [SelectResourceConfig2ErrorBody](amazon_config/errors/select_resource_config2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SelectResourceConfig2ErrorBody](amazon_config/errors/select_resource_config2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_config/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_config/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

