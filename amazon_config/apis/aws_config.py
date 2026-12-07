from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.batch_get_aggregate_resource_config_error import (
    BatchGetAggregateResourceConfigErrorBody,
    batch_get_aggregate_resource_config_error_mapper,
)
from ..errors.batch_get_resource_config_error import (
    BatchGetResourceConfigErrorBody,
    batch_get_resource_config_error_mapper,
)
from ..errors.delete_aggregation_authorization_error import (
    DeleteAggregationAuthorizationErrorBody,
    delete_aggregation_authorization_error_mapper,
)
from ..errors.delete_config_rule_error import DeleteConfigRuleErrorBody, delete_config_rule_error_mapper
from ..errors.delete_configuration_aggregator_error import (
    DeleteConfigurationAggregatorErrorBody,
    delete_configuration_aggregator_error_mapper,
)
from ..errors.delete_configuration_recorder_error import (
    DeleteConfigurationRecorderErrorBody,
    delete_configuration_recorder_error_mapper,
)
from ..errors.delete_conformance_pack_error import DeleteConformancePackErrorBody, delete_conformance_pack_error_mapper
from ..errors.delete_delivery_channel_error import DeleteDeliveryChannelErrorBody, delete_delivery_channel_error_mapper
from ..errors.delete_evaluation_results_error import (
    DeleteEvaluationResultsErrorBody,
    delete_evaluation_results_error_mapper,
)
from ..errors.delete_organization_config_rule_error import (
    DeleteOrganizationConfigRuleErrorBody,
    delete_organization_config_rule_error_mapper,
)
from ..errors.delete_organization_conformance_pack_error import (
    DeleteOrganizationConformancePackErrorBody,
    delete_organization_conformance_pack_error_mapper,
)
from ..errors.delete_pending_aggregation_request_error import (
    DeletePendingAggregationRequestErrorBody,
    delete_pending_aggregation_request_error_mapper,
)
from ..errors.delete_remediation_configuration_error import (
    DeleteRemediationConfigurationErrorBody,
    delete_remediation_configuration_error_mapper,
)
from ..errors.delete_remediation_exceptions_error import (
    DeleteRemediationExceptionsErrorBody,
    delete_remediation_exceptions_error_mapper,
)
from ..errors.delete_resource_config_error import DeleteResourceConfigErrorBody, delete_resource_config_error_mapper
from ..errors.delete_retention_configuration_error import (
    DeleteRetentionConfigurationErrorBody,
    delete_retention_configuration_error_mapper,
)
from ..errors.delete_stored_query_error import DeleteStoredQueryErrorBody, delete_stored_query_error_mapper
from ..errors.deliver_config_snapshot_error import DeliverConfigSnapshotErrorBody, deliver_config_snapshot_error_mapper
from ..errors.describe_aggregate_compliance_by_config_rules_error import (
    DescribeAggregateComplianceByConfigRulesErrorBody,
    describe_aggregate_compliance_by_config_rules_error_mapper,
)
from ..errors.describe_aggregate_compliance_by_conformance_packs_error import (
    DescribeAggregateComplianceByConformancePacksErrorBody,
    describe_aggregate_compliance_by_conformance_packs_error_mapper,
)
from ..errors.describe_aggregation_authorizations_error import (
    DescribeAggregationAuthorizationsErrorBody,
    describe_aggregation_authorizations_error_mapper,
)
from ..errors.describe_compliance_by_config_rule_error import (
    DescribeComplianceByConfigRuleErrorBody,
    describe_compliance_by_config_rule_error_mapper,
)
from ..errors.describe_compliance_by_resource_error import (
    DescribeComplianceByResourceErrorBody,
    describe_compliance_by_resource_error_mapper,
)
from ..errors.describe_config_rule_evaluation_status_error import (
    DescribeConfigRuleEvaluationStatusErrorBody,
    describe_config_rule_evaluation_status_error_mapper,
)
from ..errors.describe_config_rules_error import DescribeConfigRulesErrorBody, describe_config_rules_error_mapper
from ..errors.describe_configuration_aggregator_sources_status_error import (
    DescribeConfigurationAggregatorSourcesStatusErrorBody,
    describe_configuration_aggregator_sources_status_error_mapper,
)
from ..errors.describe_configuration_aggregators_error import (
    DescribeConfigurationAggregatorsErrorBody,
    describe_configuration_aggregators_error_mapper,
)
from ..errors.describe_configuration_recorder_status_error import (
    DescribeConfigurationRecorderStatusErrorBody,
    describe_configuration_recorder_status_error_mapper,
)
from ..errors.describe_configuration_recorders_error import (
    DescribeConfigurationRecordersErrorBody,
    describe_configuration_recorders_error_mapper,
)
from ..errors.describe_conformance_pack_compliance_error import (
    DescribeConformancePackComplianceErrorBody,
    describe_conformance_pack_compliance_error_mapper,
)
from ..errors.describe_conformance_pack_status_error import (
    DescribeConformancePackStatusErrorBody,
    describe_conformance_pack_status_error_mapper,
)
from ..errors.describe_conformance_packs_error import (
    DescribeConformancePacksErrorBody,
    describe_conformance_packs_error_mapper,
)
from ..errors.describe_delivery_channel_status_error import (
    DescribeDeliveryChannelStatusErrorBody,
    describe_delivery_channel_status_error_mapper,
)
from ..errors.describe_delivery_channels_error import (
    DescribeDeliveryChannelsErrorBody,
    describe_delivery_channels_error_mapper,
)
from ..errors.describe_organization_config_rule_statuses_error import (
    DescribeOrganizationConfigRuleStatusesErrorBody,
    describe_organization_config_rule_statuses_error_mapper,
)
from ..errors.describe_organization_config_rules_error import (
    DescribeOrganizationConfigRulesErrorBody,
    describe_organization_config_rules_error_mapper,
)
from ..errors.describe_organization_conformance_pack_statuses_error import (
    DescribeOrganizationConformancePackStatusesErrorBody,
    describe_organization_conformance_pack_statuses_error_mapper,
)
from ..errors.describe_organization_conformance_packs_error import (
    DescribeOrganizationConformancePacksErrorBody,
    describe_organization_conformance_packs_error_mapper,
)
from ..errors.describe_pending_aggregation_requests_error import (
    DescribePendingAggregationRequestsErrorBody,
    describe_pending_aggregation_requests_error_mapper,
)
from ..errors.describe_remediation_exceptions_error import (
    DescribeRemediationExceptionsErrorBody,
    describe_remediation_exceptions_error_mapper,
)
from ..errors.describe_remediation_execution_status_error import (
    DescribeRemediationExecutionStatusErrorBody,
    describe_remediation_execution_status_error_mapper,
)
from ..errors.describe_retention_configurations_error import (
    DescribeRetentionConfigurationsErrorBody,
    describe_retention_configurations_error_mapper,
)
from ..errors.get_aggregate_compliance_details_by_config_rule_error import (
    GetAggregateComplianceDetailsByConfigRuleErrorBody,
    get_aggregate_compliance_details_by_config_rule_error_mapper,
)
from ..errors.get_aggregate_config_rule_compliance_summary_error import (
    GetAggregateConfigRuleComplianceSummaryErrorBody,
    get_aggregate_config_rule_compliance_summary_error_mapper,
)
from ..errors.get_aggregate_conformance_pack_compliance_summary_error import (
    GetAggregateConformancePackComplianceSummaryErrorBody,
    get_aggregate_conformance_pack_compliance_summary_error_mapper,
)
from ..errors.get_aggregate_discovered_resource_counts_error import (
    GetAggregateDiscoveredResourceCountsErrorBody,
    get_aggregate_discovered_resource_counts_error_mapper,
)
from ..errors.get_aggregate_resource_config_error import (
    GetAggregateResourceConfigErrorBody,
    get_aggregate_resource_config_error_mapper,
)
from ..errors.get_compliance_details_by_config_rule_error import (
    GetComplianceDetailsByConfigRuleErrorBody,
    get_compliance_details_by_config_rule_error_mapper,
)
from ..errors.get_compliance_details_by_resource_error import (
    GetComplianceDetailsByResourceErrorBody,
    get_compliance_details_by_resource_error_mapper,
)
from ..errors.get_compliance_summary_by_resource_type_error import (
    GetComplianceSummaryByResourceTypeErrorBody,
    get_compliance_summary_by_resource_type_error_mapper,
)
from ..errors.get_conformance_pack_compliance_details_error import (
    GetConformancePackComplianceDetailsErrorBody,
    get_conformance_pack_compliance_details_error_mapper,
)
from ..errors.get_conformance_pack_compliance_summary_error import (
    GetConformancePackComplianceSummaryErrorBody,
    get_conformance_pack_compliance_summary_error_mapper,
)
from ..errors.get_custom_rule_policy_error import GetCustomRulePolicyErrorBody, get_custom_rule_policy_error_mapper
from ..errors.get_discovered_resource_counts_error import (
    GetDiscoveredResourceCountsErrorBody,
    get_discovered_resource_counts_error_mapper,
)
from ..errors.get_organization_config_rule_detailed_status_error import (
    GetOrganizationConfigRuleDetailedStatusErrorBody,
    get_organization_config_rule_detailed_status_error_mapper,
)
from ..errors.get_organization_conformance_pack_detailed_status_error import (
    GetOrganizationConformancePackDetailedStatusErrorBody,
    get_organization_conformance_pack_detailed_status_error_mapper,
)
from ..errors.get_organization_custom_rule_policy_error import (
    GetOrganizationCustomRulePolicyErrorBody,
    get_organization_custom_rule_policy_error_mapper,
)
from ..errors.get_resource_config_history_error import (
    GetResourceConfigHistoryErrorBody,
    get_resource_config_history_error_mapper,
)
from ..errors.get_resource_evaluation_summary_error import (
    GetResourceEvaluationSummaryErrorBody,
    get_resource_evaluation_summary_error_mapper,
)
from ..errors.get_stored_query_error import GetStoredQueryErrorBody, get_stored_query_error_mapper
from ..errors.list_aggregate_discovered_resources_error import (
    ListAggregateDiscoveredResourcesErrorBody,
    list_aggregate_discovered_resources_error_mapper,
)
from ..errors.list_conformance_pack_compliance_scores_error import (
    ListConformancePackComplianceScoresErrorBody,
    list_conformance_pack_compliance_scores_error_mapper,
)
from ..errors.list_discovered_resources_error import (
    ListDiscoveredResourcesErrorBody,
    list_discovered_resources_error_mapper,
)
from ..errors.list_resource_evaluations_error import (
    ListResourceEvaluationsErrorBody,
    list_resource_evaluations_error_mapper,
)
from ..errors.list_stored_queries_error import ListStoredQueriesErrorBody, list_stored_queries_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.put_aggregation_authorization_error import (
    PutAggregationAuthorizationErrorBody,
    put_aggregation_authorization_error_mapper,
)
from ..errors.put_config_rule_error import PutConfigRuleErrorBody, put_config_rule_error_mapper
from ..errors.put_configuration_aggregator_error import (
    PutConfigurationAggregatorErrorBody,
    put_configuration_aggregator_error_mapper,
)
from ..errors.put_configuration_recorder_error import (
    PutConfigurationRecorderErrorBody,
    put_configuration_recorder_error_mapper,
)
from ..errors.put_conformance_pack_error import PutConformancePackErrorBody, put_conformance_pack_error_mapper
from ..errors.put_delivery_channel_error import PutDeliveryChannelErrorBody, put_delivery_channel_error_mapper
from ..errors.put_evaluations_error import PutEvaluationsErrorBody, put_evaluations_error_mapper
from ..errors.put_external_evaluation_error import PutExternalEvaluationErrorBody, put_external_evaluation_error_mapper
from ..errors.put_organization_config_rule_error import (
    PutOrganizationConfigRuleErrorBody,
    put_organization_config_rule_error_mapper,
)
from ..errors.put_organization_conformance_pack_error import (
    PutOrganizationConformancePackErrorBody,
    put_organization_conformance_pack_error_mapper,
)
from ..errors.put_remediation_configurations_error import (
    PutRemediationConfigurationsErrorBody,
    put_remediation_configurations_error_mapper,
)
from ..errors.put_remediation_exceptions_error import (
    PutRemediationExceptionsErrorBody,
    put_remediation_exceptions_error_mapper,
)
from ..errors.put_resource_config_error import PutResourceConfigErrorBody, put_resource_config_error_mapper
from ..errors.put_retention_configuration_error import (
    PutRetentionConfigurationErrorBody,
    put_retention_configuration_error_mapper,
)
from ..errors.put_stored_query_error import PutStoredQueryErrorBody, put_stored_query_error_mapper
from ..errors.select_aggregate_resource_config_error import (
    SelectAggregateResourceConfigErrorBody,
    select_aggregate_resource_config_error_mapper,
)
from ..errors.select_resource_config_error import SelectResourceConfigErrorBody, select_resource_config_error_mapper
from ..errors.start_config_rules_evaluation_error import (
    StartConfigRulesEvaluationErrorBody,
    start_config_rules_evaluation_error_mapper,
)
from ..errors.start_configuration_recorder_error import (
    StartConfigurationRecorderErrorBody,
    start_configuration_recorder_error_mapper,
)
from ..errors.start_remediation_execution_error import (
    StartRemediationExecutionErrorBody,
    start_remediation_execution_error_mapper,
)
from ..errors.start_resource_evaluation_error import (
    StartResourceEvaluationErrorBody,
    start_resource_evaluation_error_mapper,
)
from ..errors.stop_configuration_recorder_error import (
    StopConfigurationRecorderErrorBody,
    stop_configuration_recorder_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_batch_get_resource_config import XAmzTargetBatchGetResourceConfigOrStr
from ..models.enums.x_amz_target_delete_aggregation_authorization import XAmzTargetDeleteAggregationAuthorizationOrStr
from ..models.enums.x_amz_target_delete_config_rule import XAmzTargetDeleteConfigRuleOrStr
from ..models.enums.x_amz_target_delete_configuration_aggregator import XAmzTargetDeleteConfigurationAggregatorOrStr
from ..models.enums.x_amz_target_delete_configuration_recorder import XAmzTargetDeleteConfigurationRecorderOrStr
from ..models.enums.x_amz_target_delete_conformance_pack import XAmzTargetDeleteConformancePackOrStr
from ..models.enums.x_amz_target_delete_delivery_channel import XAmzTargetDeleteDeliveryChannelOrStr
from ..models.enums.x_amz_target_delete_evaluation_results import XAmzTargetDeleteEvaluationResultsOrStr
from ..models.enums.x_amz_target_delete_organization_config_rule import XAmzTargetDeleteOrganizationConfigRuleOrStr
from ..models.enums.x_amz_target_delete_organization_conformance_pack import (
    XAmzTargetDeleteOrganizationConformancePackOrStr,
)
from ..models.enums.x_amz_target_delete_pending_aggregation_request import (
    XAmzTargetDeletePendingAggregationRequestOrStr,
)
from ..models.enums.x_amz_target_delete_remediation_configuration import XAmzTargetDeleteRemediationConfigurationOrStr
from ..models.enums.x_amz_target_delete_remediation_exceptions import XAmzTargetDeleteRemediationExceptionsOrStr
from ..models.enums.x_amz_target_delete_resource_config import XAmzTargetDeleteResourceConfigOrStr
from ..models.enums.x_amz_target_delete_retention_configuration import XAmzTargetDeleteRetentionConfigurationOrStr
from ..models.enums.x_amz_target_delete_stored_query import XAmzTargetDeleteStoredQueryOrStr
from ..models.enums.x_amz_target_deliver_config_snapshot import XAmzTargetDeliverConfigSnapshotOrStr
from ..models.enums.x_amz_target_describe_aggregate_compliance_by_config_rules import (
    XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr,
)
from ..models.enums.x_amz_target_describe_aggregate_compliance_by_conformance_packs import (
    XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr,
)
from ..models.enums.x_amz_target_describe_aggregation_authorizations import (
    XAmzTargetDescribeAggregationAuthorizationsOrStr,
)
from ..models.enums.x_amz_target_describe_compliance_by_config_rule import XAmzTargetDescribeComplianceByConfigRuleOrStr
from ..models.enums.x_amz_target_describe_compliance_by_resource import XAmzTargetDescribeComplianceByResourceOrStr
from ..models.enums.x_amz_target_describe_config_rule_evaluation_status import (
    XAmzTargetDescribeConfigRuleEvaluationStatusOrStr,
)
from ..models.enums.x_amz_target_describe_config_rules import XAmzTargetDescribeConfigRulesOrStr
from ..models.enums.x_amz_target_describe_configuration_aggregator_sources_status import (
    XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr,
)
from ..models.enums.x_amz_target_describe_configuration_aggregators import (
    XAmzTargetDescribeConfigurationAggregatorsOrStr,
)
from ..models.enums.x_amz_target_describe_configuration_recorder_status import (
    XAmzTargetDescribeConfigurationRecorderStatusOrStr,
)
from ..models.enums.x_amz_target_describe_configuration_recorders import XAmzTargetDescribeConfigurationRecordersOrStr
from ..models.enums.x_amz_target_describe_conformance_pack_compliance import (
    XAmzTargetDescribeConformancePackComplianceOrStr,
)
from ..models.enums.x_amz_target_describe_conformance_pack_status import XAmzTargetDescribeConformancePackStatusOrStr
from ..models.enums.x_amz_target_describe_conformance_packs import XAmzTargetDescribeConformancePacksOrStr
from ..models.enums.x_amz_target_describe_delivery_channel_status import XAmzTargetDescribeDeliveryChannelStatusOrStr
from ..models.enums.x_amz_target_describe_delivery_channels import XAmzTargetDescribeDeliveryChannelsOrStr
from ..models.enums.x_amz_target_describe_organization_config_rule_statuses import (
    XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr,
)
from ..models.enums.x_amz_target_describe_organization_config_rules import (
    XAmzTargetDescribeOrganizationConfigRulesOrStr,
)
from ..models.enums.x_amz_target_describe_organization_conformance_pack_statuses import (
    XAmzTargetDescribeOrganizationConformancePackStatusesOrStr,
)
from ..models.enums.x_amz_target_describe_organization_conformance_packs import (
    XAmzTargetDescribeOrganizationConformancePacksOrStr,
)
from ..models.enums.x_amz_target_describe_pending_aggregation_requests import (
    XAmzTargetDescribePendingAggregationRequestsOrStr,
)
from ..models.enums.x_amz_target_describe_remediation_configurations import (
    XAmzTargetDescribeRemediationConfigurationsOrStr,
)
from ..models.enums.x_amz_target_describe_remediation_exceptions import XAmzTargetDescribeRemediationExceptionsOrStr
from ..models.enums.x_amz_target_describe_remediation_execution_status import (
    XAmzTargetDescribeRemediationExecutionStatusOrStr,
)
from ..models.enums.x_amz_target_describe_retention_configurations import XAmzTargetDescribeRetentionConfigurationsOrStr
from ..models.enums.x_amz_target_get_aggregate_compliance_details_by_config_rule import (
    XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr,
)
from ..models.enums.x_amz_target_get_aggregate_config_rule_compliance_summary import (
    XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr,
)
from ..models.enums.x_amz_target_get_aggregate_conformance_pack_compliance_summary import (
    XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr,
)
from ..models.enums.x_amz_target_get_aggregate_discovered_resource_counts import (
    XAmzTargetGetAggregateDiscoveredResourceCountsOrStr,
)
from ..models.enums.x_amz_target_get_aggregate_resource_config import XAmzTargetGetAggregateResourceConfigOrStr
from ..models.enums.x_amz_target_get_compliance_details_by_config_rule import (
    XAmzTargetGetComplianceDetailsByConfigRuleOrStr,
)
from ..models.enums.x_amz_target_get_compliance_details_by_resource import XAmzTargetGetComplianceDetailsByResourceOrStr
from ..models.enums.x_amz_target_get_compliance_summary_by_config_rule import (
    XAmzTargetGetComplianceSummaryByConfigRuleOrStr,
)
from ..models.enums.x_amz_target_get_compliance_summary_by_resource_type import (
    XAmzTargetGetComplianceSummaryByResourceTypeOrStr,
)
from ..models.enums.x_amz_target_get_conformance_pack_compliance_details import (
    XAmzTargetGetConformancePackComplianceDetailsOrStr,
)
from ..models.enums.x_amz_target_get_conformance_pack_compliance_summary import (
    XAmzTargetGetConformancePackComplianceSummaryOrStr,
)
from ..models.enums.x_amz_target_get_custom_rule_policy import XAmzTargetGetCustomRulePolicyOrStr
from ..models.enums.x_amz_target_get_discovered_resource_counts import XAmzTargetGetDiscoveredResourceCountsOrStr
from ..models.enums.x_amz_target_get_organization_config_rule_detailed_status import (
    XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr,
)
from ..models.enums.x_amz_target_get_organization_conformance_pack_detailed_status import (
    XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr,
)
from ..models.enums.x_amz_target_get_organization_custom_rule_policy import (
    XAmzTargetGetOrganizationCustomRulePolicyOrStr,
)
from ..models.enums.x_amz_target_get_resource_config_history import XAmzTargetGetResourceConfigHistoryOrStr
from ..models.enums.x_amz_target_get_resource_evaluation_summary import XAmzTargetGetResourceEvaluationSummaryOrStr
from ..models.enums.x_amz_target_get_stored_query import XAmzTargetGetStoredQueryOrStr
from ..models.enums.x_amz_target_list_aggregate_discovered_resources import (
    XAmzTargetListAggregateDiscoveredResourcesOrStr,
)
from ..models.enums.x_amz_target_list_conformance_pack_compliance_scores import (
    XAmzTargetListConformancePackComplianceScoresOrStr,
)
from ..models.enums.x_amz_target_list_discovered_resources import XAmzTargetListDiscoveredResourcesOrStr
from ..models.enums.x_amz_target_list_resource_evaluations import XAmzTargetListResourceEvaluationsOrStr
from ..models.enums.x_amz_target_list_stored_queries import XAmzTargetListStoredQueriesOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_put_aggregation_authorization import XAmzTargetPutAggregationAuthorizationOrStr
from ..models.enums.x_amz_target_put_config_rule import XAmzTargetPutConfigRuleOrStr
from ..models.enums.x_amz_target_put_configuration_aggregator import XAmzTargetPutConfigurationAggregatorOrStr
from ..models.enums.x_amz_target_put_configuration_recorder import XAmzTargetPutConfigurationRecorderOrStr
from ..models.enums.x_amz_target_put_conformance_pack import XAmzTargetPutConformancePackOrStr
from ..models.enums.x_amz_target_put_delivery_channel import XAmzTargetPutDeliveryChannelOrStr
from ..models.enums.x_amz_target_put_evaluations import XAmzTargetPutEvaluationsOrStr
from ..models.enums.x_amz_target_put_external_evaluation import XAmzTargetPutExternalEvaluationOrStr
from ..models.enums.x_amz_target_put_organization_config_rule import XAmzTargetPutOrganizationConfigRuleOrStr
from ..models.enums.x_amz_target_put_organization_conformance_pack import XAmzTargetPutOrganizationConformancePackOrStr
from ..models.enums.x_amz_target_put_remediation_configurations import XAmzTargetPutRemediationConfigurationsOrStr
from ..models.enums.x_amz_target_put_remediation_exceptions import XAmzTargetPutRemediationExceptionsOrStr
from ..models.enums.x_amz_target_put_resource_config import XAmzTargetPutResourceConfigOrStr
from ..models.enums.x_amz_target_put_retention_configuration import XAmzTargetPutRetentionConfigurationOrStr
from ..models.enums.x_amz_target_put_stored_query import XAmzTargetPutStoredQueryOrStr
from ..models.enums.x_amz_target_select_aggregate_resource_config import XAmzTargetSelectAggregateResourceConfigOrStr
from ..models.enums.x_amz_target_select_resource_config import XAmzTargetSelectResourceConfigOrStr
from ..models.enums.x_amz_target_start_config_rules_evaluation import XAmzTargetStartConfigRulesEvaluationOrStr
from ..models.enums.x_amz_target_start_configuration_recorder import XAmzTargetStartConfigurationRecorderOrStr
from ..models.enums.x_amz_target_start_remediation_execution import XAmzTargetStartRemediationExecutionOrStr
from ..models.enums.x_amz_target_start_resource_evaluation import XAmzTargetStartResourceEvaluationOrStr
from ..models.enums.x_amz_target_stop_configuration_recorder import XAmzTargetStopConfigurationRecorderOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..server.server import Server


class AwsConfig:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsConfigWithRawResponse(client, server, auth)

    def batch_get_aggregate_resource_config(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the current configuration items for resources that are present in your Config aggregator. The
        operation also returns a list of resources that are not processed in the current request. If there are no
        unprocessed resources, the operation returns an empty unprocessedResourceIdentifiers list. The API does not
        return results for deleted resources. The API does not return tags and relationships.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationAggregatorException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_aggregate_resource_config(x_amz_target, request_options=request_options)
        )

    def batch_get_resource_config(
        self,
        x_amz_target: XAmzTargetBatchGetResourceConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the BaseConfigurationItem for one or more requested resources. The operation also returns a list of
        resources that are not processed in the current request. If there are no unprocessed resources, the operation
        returns an empty unprocessedResourceKeys list. The API does not return results for deleted resources. The API
        does not return any tags for the requested resources. This information is filtered out of the
        supplementaryConfiguration section of the API response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoAvailableConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_resource_config(x_amz_target, request_options=request_options))

    def delete_aggregation_authorization(
        self,
        x_amz_target: XAmzTargetDeleteAggregationAuthorizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the authorization granted to the specified configuration aggregator account in a specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_aggregation_authorization(x_amz_target, request_options=request_options)
        )

    def delete_config_rule(
        self, x_amz_target: XAmzTargetDeleteConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified Config rule and all of its evaluation results. Config sets the state of a rule to
        DELETING until the deletion is complete. You cannot update a rule while it is in this state. If you make a
        PutConfigRule or DeleteConfigRule request for the rule, you will receive a ResourceInUseException. You can check
        the state of a rule by using the DescribeConfigRules request. Recommendation: Consider excluding the
        AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will
        not be recorde

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigRuleException; ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_config_rule(x_amz_target, request_options=request_options))

    def delete_configuration_aggregator(
        self,
        x_amz_target: XAmzTargetDeleteConfigurationAggregatorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified configuration aggregator and the aggregated data associated with the aggregator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationAggregatorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_configuration_aggregator(x_amz_target, request_options=request_options)
        )

    def delete_configuration_recorder(
        self,
        x_amz_target: XAmzTargetDeleteConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the customer managed configuration recorder. This operation does not delete the configuration
        information that was previously recorded. You will be able to access the previously recorded information by
        using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config
        console until you have created a new customer managed configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationRecorderException; UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_configuration_recorder(x_amz_target, request_options=request_options)
        )

    def delete_conformance_pack(
        self, x_amz_target: XAmzTargetDeleteConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified conformance pack and all the Config rules, remediation actions, and all evaluation
        results within that conformance pack. Config sets the conformance pack to DELETE_IN_PROGRESS until the deletion
        is complete. You cannot update a conformance pack while it is in this state. Recommendation: Consider excluding
        the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will
        not be recorded in the associated resource’s history.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConformancePackException; ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_conformance_pack(x_amz_target, request_options=request_options))

    def delete_delivery_channel(
        self, x_amz_target: XAmzTargetDeleteDeliveryChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the delivery channel. Before you can delete the delivery channel, you must stop the customer managed
        configuration recorder. You can use the StopConfigurationRecorder operation to stop the customer managed
        configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LastDeliveryChannelDeleteFailedException; NoSuchDeliveryChannelException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_delivery_channel(x_amz_target, request_options=request_options))

    def delete_evaluation_results(
        self,
        x_amz_target: XAmzTargetDeleteEvaluationResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the evaluation results for the specified Config rule. You can specify one Config rule per request.
        After you delete the evaluation results, you can call the StartConfigRulesEvaluation API to start evaluating
        your Amazon Web Services resources against the rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigRuleException; ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_evaluation_results(x_amz_target, request_options=request_options))

    def delete_organization_config_rule(
        self,
        x_amz_target: XAmzTargetDeleteOrganizationConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified organization Config rule and all of its evaluation results from all member accounts in
        that organization. Only a management account and a delegated administrator account can delete an organization
        Config rule. When calling this API with a delegated administrator, you must ensure Organizations
        ListDelegatedAdministrator permissions are added. Config sets the state of a rule to DELETE_IN_PROGRESS until
        the deletion is complete. You cannot update a rule while it is in this state. Recommendation: Consider excluding
        the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchOrganizationConfigRuleException; OrganizationAccessDeniedException; ResourceInUseException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_organization_config_rule(x_amz_target, request_options=request_options)
        )

    def delete_organization_conformance_pack(
        self,
        x_amz_target: XAmzTargetDeleteOrganizationConformancePackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified organization conformance pack and all of the Config rules and remediation actions from
        all member accounts in that organization. Only a management account or a delegated administrator account can
        delete an organization conformance pack. When calling this API with a delegated administrator, you must ensure
        Organizations ListDelegatedAdministrator permissions are added. Config sets the state of a conformance pack to
        DELETE_IN_PROGRESS until the deletion is complete. You cannot update a conformance pack while it is in this
        state. Recommendation: Consider excluding the AWS::Config::ResourceCompliance resource type from recording
        before deleting rules Deleting rules creates configuration items (CIs) for AWS::Config::ResourceCompliance that
        can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of
        resource types, this can lead to a spike in the number of CIs recorded. To avoid the associated costs, you can
        opt to disable recording for the AWS::Config::ResourceCompliance resource type before deleting rules, and
        re-enable recording after the rules have been deleted. However, since deleting rules is an asynchronous

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchOrganizationConformancePackException; OrganizationAccessDeniedException;
                ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_organization_conformance_pack(x_amz_target, request_options=request_options)
        )

    def delete_pending_aggregation_request(
        self,
        x_amz_target: XAmzTargetDeletePendingAggregationRequestOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes pending authorization requests for a specified aggregator account in a specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_pending_aggregation_request(x_amz_target, request_options=request_options)
        )

    def delete_remediation_configuration(
        self,
        x_amz_target: XAmzTargetDeleteRemediationConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the remediation configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException;
                NoSuchRemediationConfigurationException; RemediationInProgressException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_remediation_configuration(x_amz_target, request_options=request_options)
        )

    def delete_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetDeleteRemediationExceptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes one or more remediation exceptions mentioned in the resource keys. Config generates a remediation
        exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions
        blocks auto-remediation until the exception is cleared.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchRemediationExceptionException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_remediation_exceptions(x_amz_target, request_options=request_options)
        )

    def delete_resource_config(
        self, x_amz_target: XAmzTargetDeleteResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Records the configuration state for a custom resource that has been deleted. This API records a new
        ConfigurationItem with a ResourceDeleted status. You can retrieve the ConfigurationItems recorded for this
        resource in your Config History.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoRunningConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_resource_config(x_amz_target, request_options=request_options))

    def delete_retention_configuration(
        self,
        x_amz_target: XAmzTargetDeleteRetentionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the retention configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; NoSuchRetentionConfigurationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_retention_configuration(x_amz_target, request_options=request_options)
        )

    def delete_stored_query(
        self, x_amz_target: XAmzTargetDeleteStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the stored query for a single Amazon Web Services account and a single Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_stored_query(x_amz_target, request_options=request_options))

    def deliver_config_snapshot(
        self, x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Schedules delivery of a configuration snapshot to the Amazon S3 bucket in the specified delivery channel.
        After the delivery has started, Config sends the following notifications using an Amazon SNS topic that you have
        specified. Notification of the start of the delivery. Notification of the completion of the delivery, if the
        delivery was successfully completed. Notification of delivery failure, if the delivery failed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoAvailableConfigurationRecorderException; NoRunningConfigurationRecorderException;
                NoSuchDeliveryChannelException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deliver_config_snapshot(x_amz_target, request_options=request_options))

    def describe_aggregate_compliance_by_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of compliant and noncompliant rules with the number of resources for compliant and
        noncompliant rules. Does not display rules that do not have compliance results. The results can return an empty
        result page, but if you have a nextToken, the results are displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_aggregate_compliance_by_config_rules(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_aggregate_compliance_by_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the existing and deleted conformance packs and their associated compliance status with the
        count of compliant and noncompliant Config rules within each conformance pack. Also returns the total rule count
        which includes compliant rules, noncompliant rules, and rules that cannot be evaluated due to insufficient data.
        The results can return an empty result page, but if you have a nextToken, the results are displayed on the next
        page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_aggregate_compliance_by_conformance_packs(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_aggregation_authorizations(
        self,
        x_amz_target: XAmzTargetDescribeAggregationAuthorizationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of authorizations granted to various aggregator accounts and regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_aggregation_authorizations(x_amz_target, request_options=request_options)
        )

    def describe_compliance_by_config_rule(
        self,
        x_amz_target: XAmzTargetDescribeComplianceByConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Indicates whether the specified Config rules are compliant. If a rule is noncompliant, this operation returns
        the number of Amazon Web Services resources that do not comply with the rule. A rule is compliant if all of the
        evaluated resources comply with it. It is noncompliant if any of these resources do not comply. If Config has no
        current evaluation results for the rule, it returns INSUFFICIENT_DATA. This result might indicate one of the
        following conditions: Config has never invoked an evaluation for the rule. To check whether it has, use the
        DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime.
        The rule's Lambda function is failing to send evaluation results to Config. Verify that the role you assigned to
        your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom rule, verify
        that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda function has
        returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or removed from
        the rule's scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchConfigRuleException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_compliance_by_config_rule(x_amz_target, request_options=request_options)
        )

    def describe_compliance_by_resource(
        self,
        x_amz_target: XAmzTargetDescribeComplianceByResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Indicates whether the specified Amazon Web Services resources are compliant. If a resource is noncompliant,
        this operation returns the number of Config rules that the resource does not comply with. A resource is
        compliant if it complies with all the Config rules that evaluate it. It is noncompliant if it does not comply
        with one or more of these rules. If Config has no current evaluation results for the resource, it returns
        INSUFFICIENT_DATA. This result might indicate one of the following conditions about the rules that evaluate the
        resource: Config has never invoked an evaluation for the rule. To check whether it has, use the
        DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime.
        The rule's Lambda function is failing to send evaluation results to Config. Verify that the role that you
        assigned to your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom
        rule, verify that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda
        function has returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or
        removed from

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_compliance_by_resource(x_amz_target, request_options=request_options)
        )

    def describe_config_rule_evaluation_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigRuleEvaluationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns status information for each of your Config managed rules. The status includes information such as the
        last time Config invoked the rule, the last time Config failed to invoke the rule, and the related error for the
        last failure.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchConfigRuleException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_config_rule_evaluation_status(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_config_rules(
        self, x_amz_target: XAmzTargetDescribeConfigRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns details about your Config rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchConfigRuleException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_config_rules(x_amz_target, request_options=request_options))

    def describe_configuration_aggregator_sources_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns status information for sources within an aggregator. The status includes information about the last
        time Config verified authorization between the source account and an aggregator account. In case of a failure,
        the status contains the related error code or message.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConfigurationAggregatorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_configuration_aggregator_sources_status(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_configuration_aggregators(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationAggregatorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of one or more configuration aggregators. If the configuration aggregator is not
        specified, this operation returns the details for all the configuration aggregators associated with the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConfigurationAggregatorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_configuration_aggregators(x_amz_target, request_options=request_options)
        )

    def describe_configuration_recorder_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationRecorderStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the current status of the configuration recorder you specify as well as the status of the last
        recording event for the configuration recorders. For a detailed status of recording events over time, add your
        Config events to Amazon CloudWatch metrics and use CloudWatch metrics. If a configuration recorder is not
        specified, this operation returns the status for the customer managed configuration recorder configured for the
        account, if applicable. When making a request to this operation, you can only specify one configuration
        recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_configuration_recorder_status(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_configuration_recorders(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationRecordersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details for the configuration recorder you specify. If a configuration recorder is not specified,
        this operation returns details for the customer managed configuration recorder configured for the account, if
        applicable. When making a request to this operation, you can only specify one configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_configuration_recorders(x_amz_target, request_options=request_options)
        )

    def describe_conformance_pack_compliance(
        self,
        x_amz_target: XAmzTargetDescribeConformancePackComplianceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns compliance details for each rule in that conformance pack. You must provide exact rule names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConfigRuleInConformancePackException; NoSuchConformancePackException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_conformance_pack_compliance(x_amz_target, request_options=request_options)
        )

    def describe_conformance_pack_status(
        self,
        x_amz_target: XAmzTargetDescribeConformancePackStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides one or more conformance packs deployment status. If there are no conformance packs then you will see
        an empty result.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_conformance_pack_status(x_amz_target, request_options=request_options)
        )

    def describe_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeConformancePacksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of one or more conformance packs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConformancePackException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_conformance_packs(x_amz_target, request_options=request_options))

    def describe_delivery_channel_status(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryChannelStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the current status of the specified delivery channel. If a delivery channel is not specified, this
        operation returns the current status of all delivery channels associated with the account. Currently, you can
        specify only one delivery channel per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchDeliveryChannelException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_delivery_channel_status(x_amz_target, request_options=request_options)
        )

    def describe_delivery_channels(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryChannelsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details about the specified delivery channel. If a delivery channel is not specified, this operation
        returns the details of all delivery channels associated with the account. Currently, you can specify only one
        delivery channel per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchDeliveryChannelException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_delivery_channels(x_amz_target, request_options=request_options))

    def describe_organization_config_rule_statuses(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides organization Config rule deployment status for an organization. The status is not considered
        successful until organization Config rule is successfully deployed in all the member accounts with an exception
        of excluded accounts. When you specify the limit and the next token, you receive a paginated response. Limit and
        next token are not applicable if you specify organization Config rule names. It is only applicable, when you
        request all the organization Config rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConfigRuleException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_organization_config_rule_statuses(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_organization_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConfigRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of organization Config rules. When you specify the limit and the next token, you receive a
        paginated response. Limit and next token are not applicable if you specify organization Config rule names. It is
        only applicable, when you request all the organization Config rules. For accounts within an organization If you
        deploy an organizational rule or conformance pack in an organization administrator account, and then establish a
        delegated administrator and deploy an organizational rule or conformance pack in the delegated administrator
        account, you won't be able to see the organizational rule or conformance pack in the organization administrator
        account from the delegated administrator account or see the organizational rule or conformance pack in the
        delegated administrator account from organization administrator account. The DescribeOrganizationConfigRules and
        DescribeOrganizationConformancePacks APIs can only see and interact with the organization-related resource that
        were deployed from within the account calling those APIs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConfigRuleException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_organization_config_rules(x_amz_target, request_options=request_options)
        )

    def describe_organization_conformance_pack_statuses(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConformancePackStatusesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides organization conformance pack deployment status for an organization. The status is not considered
        successful until organization conformance pack is successfully deployed in all the member accounts with an
        exception of excluded accounts. When you specify the limit and the next token, you receive a paginated response.
        Limit and next token are not applicable if you specify organization conformance pack names. They are only
        applicable, when you request all the organization conformance packs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConformancePackException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_organization_conformance_pack_statuses(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_organization_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConformancePacksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of organization conformance packs. When you specify the limit and the next token, you receive
        a paginated response. Limit and next token are not applicable if you specify organization conformance packs
        names. They are only applicable, when you request all the organization conformance packs. For accounts within an
        organization If you deploy an organizational rule or conformance pack in an organization administrator account,
        and then establish a delegated administrator and deploy an organizational rule or conformance pack in the
        delegated administrator account, you won't be able to see the organizational rule or conformance pack in the
        organization administrator account from the delegated administrator account or see the organizational rule or
        conformance pack in the delegated administrator account from organization administrator account. The
        DescribeOrganizationConfigRules and DescribeOrganizationConformancePacks APIs can only see and interact with the
        organization-related resource that were deployed from within the account calling those APIs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConformancePackException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_organization_conformance_packs(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_pending_aggregation_requests(
        self,
        x_amz_target: XAmzTargetDescribePendingAggregationRequestsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all pending aggregation requests.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_pending_aggregation_requests(x_amz_target, request_options=request_options)
        )

    def describe_remediation_configurations(
        self,
        x_amz_target: XAmzTargetDescribeRemediationConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of one or more remediation configurations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_remediation_configurations(x_amz_target, request_options=request_options)
        )

    def describe_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetDescribeRemediationExceptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of one or more remediation exceptions. A detailed view of a remediation exception for a
        set of resources that includes an explanation of an exception and the time when the exception will be deleted.
        When you specify the limit and the next token, you receive a paginated response. Config generates a remediation
        exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions
        blocks auto-remediation until the exception is cleared. When you specify the limit and the next token, you
        receive a paginated response. Limit and next token are not applicable if you request resources in batch. It is
        only applicable, when you request all resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_remediation_exceptions(x_amz_target, request_options=request_options)
        )

    def describe_remediation_execution_status(
        self,
        x_amz_target: XAmzTargetDescribeRemediationExecutionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a detailed view of a Remediation Execution for a set of resources including state, timestamps for
        when steps for the remediation execution occur, and any error messages for steps that have failed. When you
        specify the limit and the next token, you receive a paginated response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchRemediationConfigurationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_remediation_execution_status(x_amz_target, request_options=request_options)
        )

    def describe_retention_configurations(
        self,
        x_amz_target: XAmzTargetDescribeRetentionConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of one or more retention configurations. If the retention configuration name is not
        specified, this operation returns the details for all the retention configurations for that account. Currently,
        Config supports only one retention configuration per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchRetentionConfigurationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_retention_configurations(x_amz_target, request_options=request_options)
        )

    def get_aggregate_compliance_details_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the evaluation results for the specified Config rule for a specific resource in a rule. The results
        indicate which Amazon Web Services resources were evaluated by the rule, when each resource was last evaluated,
        and whether each resource complies with the rule. The results can return an empty result page. But if you have a
        nextToken, the results are displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_aggregate_compliance_details_by_config_rule(
                x_amz_target, request_options=request_options
            ),
        )

    def get_aggregate_config_rule_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of compliant and noncompliant rules for one or more accounts and regions in an aggregator.
        The results can return an empty result page, but if you have a nextToken, the results are displayed on the next
        page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_aggregate_config_rule_compliance_summary(
                x_amz_target, request_options=request_options
            ),
        )

    def get_aggregate_conformance_pack_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the count of compliant and noncompliant conformance packs across all Amazon Web Services accounts and
        Amazon Web Services Regions in an aggregator. You can filter based on Amazon Web Services account ID or Amazon
        Web Services Region. The results can return an empty result page, but if you have a nextToken, the results are
        displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_aggregate_conformance_pack_compliance_summary(
                x_amz_target, request_options=request_options
            ),
        )

    def get_aggregate_discovered_resource_counts(
        self,
        x_amz_target: XAmzTargetGetAggregateDiscoveredResourceCountsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the resource counts across accounts and regions that are present in your Config aggregator. You can
        request the resource counts by providing filters and GroupByKey. For example, if the input contains accountID
        12345678910 and region us-east-1 in filters, the API returns the count of resources in account ID 12345678910
        and region us-east-1. If the input contains ACCOUNT_ID as a GroupByKey, the API returns resource counts for all
        source accounts that are present in your aggregator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_aggregate_discovered_resource_counts(
                x_amz_target, request_options=request_options
            ),
        )

    def get_aggregate_resource_config(
        self,
        x_amz_target: XAmzTargetGetAggregateResourceConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns configuration item that is aggregated for your specific resource in a specific source account and
        region. The API does not return results for deleted resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationAggregatorException; OversizedConfigurationItemException;
                ResourceNotDiscoveredException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_aggregate_resource_config(x_amz_target, request_options=request_options)
        )

    def get_compliance_details_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetComplianceDetailsByConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the evaluation results for the specified Config rule. The results indicate which Amazon Web Services
        resources were evaluated by the rule, when each resource was last evaluated, and whether each resource complies
        with the rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchConfigRuleException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_compliance_details_by_config_rule(x_amz_target, request_options=request_options)
        )

    def get_compliance_details_by_resource(
        self,
        x_amz_target: XAmzTargetGetComplianceDetailsByResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the evaluation results for the specified Amazon Web Services resource. The results indicate which
        Config rules were used to evaluate the resource, when each rule was last invoked, and whether the resource
        complies with each rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_compliance_details_by_resource(x_amz_target, request_options=request_options)
        )

    def get_compliance_summary_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetComplianceSummaryByConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of Config rules that are compliant and noncompliant, up to a maximum of 25 for each.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_compliance_summary_by_config_rule(x_amz_target, request_options=request_options)
        )

    def get_compliance_summary_by_resource_type(
        self,
        x_amz_target: XAmzTargetGetComplianceSummaryByResourceTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of resources that are compliant and the number that are noncompliant. You can specify one
        or more resource types to get these numbers for each resource type. The maximum number returned is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_compliance_summary_by_resource_type(
                x_amz_target, request_options=request_options
            ),
        )

    def get_conformance_pack_compliance_details(
        self,
        x_amz_target: XAmzTargetGetConformancePackComplianceDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns compliance details of a conformance pack for all Amazon Web Services resources that are monitered by
        conformance pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConfigRuleInConformancePackException; NoSuchConformancePackException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_conformance_pack_compliance_details(
                x_amz_target, request_options=request_options
            ),
        )

    def get_conformance_pack_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetConformancePackComplianceSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns compliance details for the conformance pack based on the cumulative compliance results of all the
        rules in that conformance pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConformancePackException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_conformance_pack_compliance_summary(
                x_amz_target, request_options=request_options
            ),
        )

    def get_custom_rule_policy(
        self, x_amz_target: XAmzTargetGetCustomRulePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the policy definition containing the logic for your Config Custom Policy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigRuleException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_custom_rule_policy(x_amz_target, request_options=request_options))

    def get_discovered_resource_counts(
        self,
        x_amz_target: XAmzTargetGetDiscoveredResourceCountsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the resource types, the number of each resource type, and the total number of resources that Config
        is recording in this region for your Amazon Web Services account. Example Config is recording three resource
        types in the US East (Ohio) Region for your account: 25 EC2 instances, 20 IAM users, and 15 S3 buckets. You make
        a call to the GetDiscoveredResourceCounts action and specify that you want all resource types. Config returns
        the following: The resource types (EC2 instances, IAM users, and S3 buckets). The number of each resource type
        (25, 20, and 15). The total number of all resources (60). The response is paginated. By default, Config lists
        100 ResourceCount objects on each page. You can customize this number with the limit parameter. The response
        includes a nextToken string. To get the next page of results, run the request again and specify the string for
        the nextToken parameter. If you make a call to the GetDiscoveredResourceCounts action, you might not immediately
        receive resource counts in the following situations: You are a new Config customer. You just enabled resource
        recording. It might take a few minutes for Config to record and count your resources. Wait a few

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_discovered_resource_counts(x_amz_target, request_options=request_options)
        )

    def get_organization_config_rule_detailed_status(
        self,
        x_amz_target: XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed status for each member account within an organization for a given organization Config rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConfigRuleException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_organization_config_rule_detailed_status(
                x_amz_target, request_options=request_options
            ),
        )

    def get_organization_conformance_pack_detailed_status(
        self,
        x_amz_target: XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed status for each member account within an organization for a given organization conformance
        pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConformancePackException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_organization_conformance_pack_detailed_status(
                x_amz_target, request_options=request_options
            ),
        )

    def get_organization_custom_rule_policy(
        self,
        x_amz_target: XAmzTargetGetOrganizationCustomRulePolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the policy definition containing the logic for your organization Config Custom Policy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchOrganizationConfigRuleException; OrganizationAccessDeniedException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_organization_custom_rule_policy(x_amz_target, request_options=request_options)
        )

    def get_resource_config_history(
        self,
        x_amz_target: XAmzTargetGetResourceConfigHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """For accurate reporting on the compliance status, you must record the AWS::Config::ResourceCompliance resource
        type. For more information, see Recording Amazon Web Services Resources in the Config Resources Developer Guide.
        Returns a list of configurations items (CIs) for the specified resource. Contents The list contains details
        about each state of the resource during the specified time interval. If you specified a retention period to
        retain your CIs between a minimum of 30 days and a maximum of 7 years (2557 days), Config returns the CIs for
        the specified retention period. Pagination The response is paginated. By default, Config returns a limit of 10
        configuration items per page. You can customize this number with the limit parameter. The response includes a
        nextToken string. To get the next page of results, run the request again and specify the string for the
        nextToken parameter. Each call to the API is limited to span a duration of seven days. It is likely that the
        number of records returned is smaller than the specified limit. In such cases, you can make another call, using
        the nextToken.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidTimeRangeException;
                NoAvailableConfigurationRecorderException; ResourceNotDiscoveredException; ValidationException ``error``
                is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_resource_config_history(x_amz_target, request_options=request_options)
        )

    def get_resource_evaluation_summary(
        self,
        x_amz_target: XAmzTargetGetResourceEvaluationSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a summary of resource evaluation for the specified resource evaluation ID from the proactive rules
        that were run. The results indicate which evaluation context was used to evaluate the rules, which resource
        details were evaluated, the evaluation mode that was run, and whether the resource details comply with the
        configuration of the proactive rules. To see additional information about the evaluation result, such as which
        rule flagged a resource as NON_COMPLIANT, use the GetComplianceDetailsByResource API. For more information, see
        the Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_resource_evaluation_summary(x_amz_target, request_options=request_options)
        )

    def get_stored_query(
        self, x_amz_target: XAmzTargetGetStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the details of a specific stored query.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_stored_query(x_amz_target, request_options=request_options))

    def list_aggregate_discovered_resources(
        self,
        x_amz_target: XAmzTargetListAggregateDiscoveredResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a resource type and returns a list of resource identifiers that are aggregated for a specific
        resource type across accounts and regions. A resource identifier includes the resource type, ID, (if available)
        the custom resource name, source account, and source region. You can narrow the results to include only
        resources that have specific resource IDs, or a resource name, or source account ID, or source region. For
        example, if the input consists of accountID 12345678910 and the region is us-east-1 for resource type
        AWS::EC2::Instance then the API returns all the EC2 instance identifiers of accountID 12345678910 and region
        us-east-1.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_aggregate_discovered_resources(x_amz_target, request_options=request_options)
        )

    def list_conformance_pack_compliance_scores(
        self,
        x_amz_target: XAmzTargetListConformancePackComplianceScoresOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of conformance pack compliance scores. A compliance score is the percentage of the number of
        compliant rule-resource combinations in a conformance pack compared to the number of total possible
        rule-resource combinations in the conformance pack. This metric provides you with a high-level view of the
        compliance state of your conformance packs. You can use it to identify, investigate, and understand the level of
        compliance in your conformance packs. Conformance packs with no evaluation results will have a compliance score
        of INSUFFICIENT_DATA.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_conformance_pack_compliance_scores(
                x_amz_target, request_options=request_options
            ),
        )

    def list_discovered_resources(
        self,
        x_amz_target: XAmzTargetListDiscoveredResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of resource resource identifiers for the specified resource types for the resources of that
        type. A resource identifier includes the resource type, ID, and (if available) the custom resource name. The
        results consist of resources that Config has discovered, including those that Config is not currently recording.
        You can narrow the results to include only resources that have specific resource IDs or a resource name. You can
        specify either resource IDs or a resource name, but not both, in the same request. CloudFormation stack
        recording behavior in Config When a CloudFormation stack fails to create (for example, it enters the
        ROLLBACK_FAILED state), Config does not record a configuration item (CI) for that stack. Configuration items are
        only recorded for stacks that reach the following states: CREATE_COMPLETE UPDATE_COMPLETE
        UPDATE_ROLLBACK_COMPLETE UPDATE_ROLLBACK_FAILED DELETE_FAILED DELETE_COMPLETE Because no CI is created for a
        failed stack creation, you won't see configuration history for that stack in Config, even after the stack is
        deleted. This helps make sure that Config only tracks resources that were successfully provisioned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoAvailableConfigurationRecorderException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_discovered_resources(x_amz_target, request_options=request_options))

    def list_resource_evaluations(
        self,
        x_amz_target: XAmzTargetListResourceEvaluationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of proactive resource evaluations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; InvalidTimeRangeException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_resource_evaluations(x_amz_target, request_options=request_options))

    def list_stored_queries(
        self, x_amz_target: XAmzTargetListStoredQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the stored queries for a single Amazon Web Services account and a single Amazon Web Services Region.
        The default is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_stored_queries(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List the tags for Config resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; ResourceNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def put_aggregation_authorization(
        self,
        x_amz_target: XAmzTargetPutAggregationAuthorizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Authorizes the aggregator account and region to collect data from the source account and region. Tags are
        added at creation and cannot be updated with this operation PutAggregationAuthorization is an idempotent API.
        Subsequent requests won’t create a duplicate resource if one was already created. If a following request has
        different tags values, Config will ignore these differences and treat it as an idempotent request of the
        previous. In this case, tags will not be updated, even if they are different. Use TagResource and UntagResource
        to update tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_aggregation_authorization(x_amz_target, request_options=request_options)
        )

    def put_config_rule(
        self, x_amz_target: XAmzTargetPutConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates an Config rule to evaluate if your Amazon Web Services resources comply with your desired
        configurations. For information on how many Config rules you can have per account, see Service Limits in the
        Config Developer Guide. There are two types of rules: Config Managed Rules and Config Custom Rules. You can use
        PutConfigRule to create both Config Managed Rules and Config Custom Rules. Config Managed Rules are predefined,
        customizable rules created by Config. For a list of managed rules, see List of Config Managed Rules. If you are
        adding an Config managed rule, you must specify the rule's identifier for the SourceIdentifier key. Config
        Custom Rules are rules that you create from scratch. There are two ways to create Config custom rules: with
        Lambda functions ( Lambda Developer Guide) and with Guard (Guard GitHub Repository), a policy-as-code language.
        Config custom rules created with Lambda are called Config Custom Lambda Rules and Config custom rules created
        with Guard are called Config Custom Policy Rules. If you are adding a new Config Custom Lambda rule, you first
        need to create an Lambda function that the rule invokes to evaluate your resources. When you use PutC

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException;
                MaxNumberOfConfigRulesExceededException; NoAvailableConfigurationRecorderException;
                ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_config_rule(x_amz_target, request_options=request_options))

    def put_configuration_aggregator(
        self,
        x_amz_target: XAmzTargetPutConfigurationAggregatorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates and updates the configuration aggregator with the selected source accounts and regions. The source
        account can be individual account(s) or an organization. accountIds that are passed will be replaced with
        existing accounts. If you want to add additional accounts into the aggregator, call
        DescribeConfigurationAggregators to get the previous accounts and then append new ones. Config should be enabled
        in source accounts and regions you want to aggregate. If your source type is an organization, you must be signed
        in to the management account or a registered delegated administrator and all the features must be enabled in
        your organization. If the caller is a management account, Config calls EnableAwsServiceAccess API to enable
        integration between Config and Organizations. If the caller is a registered delegated administrator, Config
        calls ListDelegatedAdministrators API to verify whether the caller is a valid delegated administrator. To
        register a delegated administrator, see Register a Delegated Administrator in the Config developer guide. Tags
        are added at creation and cannot be updated with this operation PutConfigurationAggregator is an idempotent API.
        Subsequent requests wo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidRoleException; LimitExceededException;
                NoAvailableOrganizationException; OrganizationAccessDeniedException;
                OrganizationAllFeaturesNotEnabledException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_configuration_aggregator(x_amz_target, request_options=request_options)
        )

    def put_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the customer managed configuration recorder. You can use this operation to create a new
        customer managed configuration recorder or to update the roleARN and the recordingGroup for an existing customer
        managed configuration recorder. To start the customer managed configuration recorder and begin recording
        configuration changes for the resource types you specify, use the StartConfigurationRecorder operation. For more
        information, see Working with the Configuration Recorder in the Config Developer Guide. One customer managed
        configuration recorder per account per Region You can create only one customer managed configuration recorder
        for each account for each Amazon Web Services Region. Default is to record all supported resource types,
        excluding the global IAM resource types If you have not specified values for the recordingGroup field, the
        default for the customer managed configuration recorder is to record all supported resource types, excluding the
        global IAM resource types: AWS::IAM::Group, AWS::IAM::Policy, AWS::IAM::Role, and AWS::IAM::User. Tags are added
        at creation and cannot be updated PutConfigurationRecorder is an idempotent API. Subsequent requests won’

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRecorderNameException; InvalidRecordingGroupException; InvalidRoleException;
                MaxNumberOfConfigurationRecordersExceededException; UnmodifiableEntityException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_configuration_recorder(x_amz_target, request_options=request_options))

    def put_conformance_pack(
        self, x_amz_target: XAmzTargetPutConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a conformance pack. A conformance pack is a collection of Config rules that can be easily
        deployed in an account and a region and across an organization. For information on how many conformance packs
        you can have per account, see Service Limits in the Config Developer Guide. When you use PutConformancePack to
        deploy conformance packs in your account, the operation can create Config rules and remediation actions without
        requiring config:PutConfigRule or config:PutRemediationConfigurations permissions in your account IAM policies.
        This API uses the AWSServiceRoleForConfigConforms service-linked role in your account to create conformance pack
        resources. This service-linked role includes the permissions to create Config rules and remediation
        configurations, even if your account IAM policies explicitly deny these actions. This API creates a
        service-linked role AWSServiceRoleForConfigConforms in your account. The service-linked role is created only
        when the role does not exist in your account. You must specify only one of the follow parameters: TemplateS3Uri,
        TemplateBody or TemplateSSMDocumentDetails. Tags are added at creation and cannot be updated with this operatio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConformancePackTemplateValidationException; InsufficientPermissionsException;
                InvalidParameterValueException; MaxNumberOfConformancePacksExceededException; ResourceInUseException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_conformance_pack(x_amz_target, request_options=request_options))

    def put_delivery_channel(
        self, x_amz_target: XAmzTargetPutDeliveryChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates a delivery channel to deliver configuration information and other compliance information.
        You can use this operation to create a new delivery channel or to update the Amazon S3 bucket and the Amazon SNS
        topic of an existing delivery channel. For more information, see Working with the Delivery Channel in the Config
        Developer Guide. One delivery channel per account per Region You can have only one delivery channel for each
        account for each Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientDeliveryPolicyException; InvalidDeliveryChannelNameException;
                InvalidS3KeyPrefixException; InvalidS3KmsKeyArnException; InvalidSNSTopicARNException;
                MaxNumberOfDeliveryChannelsExceededException; NoAvailableConfigurationRecorderException;
                NoSuchBucketException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_delivery_channel(x_amz_target, request_options=request_options))

    def put_evaluations(
        self, x_amz_target: XAmzTargetPutEvaluationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Used by an Lambda function to deliver evaluation results to Config. This operation is required in every
        Lambda function that is invoked by an Config rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidResultTokenException; NoSuchConfigRuleException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.put_evaluations(x_amz_target, request_options=request_options))

    def put_external_evaluation(
        self, x_amz_target: XAmzTargetPutExternalEvaluationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Add or updates the evaluations for process checks. This API checks if the rule is a process check when the
        name of the Config rule is provided.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; NoSuchConfigRuleException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_external_evaluation(x_amz_target, request_options=request_options))

    def put_organization_config_rule(
        self,
        x_amz_target: XAmzTargetPutOrganizationConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an Config rule for your entire organization to evaluate if your Amazon Web Services resources
        comply with your desired configurations. For information on how many organization Config rules you can have per
        account, see Service Limits in the Config Developer Guide. Only a management account and a delegated
        administrator can create or update an organization Config rule. When calling this API with a delegated
        administrator, you must ensure Organizations ListDelegatedAdministrator permissions are added. An organization
        can have up to 3 delegated administrators. This API enables organization service access through the
        EnableAWSServiceAccess action and creates a service-linked role AWSServiceRoleForConfigMultiAccountSetup in the
        management or delegated administrator account of your organization. The service-linked role is created only when
        the role does not exist in the caller account. Config verifies the existence of role with GetRole action. To use
        this API with delegated administrator, register a delegated administrator by calling Amazon Web Services
        Organization register-delegated-administrator for config-multiaccountsetup.amazonaws.com. There are two types of
        rules:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException;
                MaxNumberOfOrganizationConfigRulesExceededException; NoAvailableOrganizationException;
                OrganizationAccessDeniedException; OrganizationAllFeaturesNotEnabledException; ResourceInUseException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_organization_config_rule(x_amz_target, request_options=request_options)
        )

    def put_organization_conformance_pack(
        self,
        x_amz_target: XAmzTargetPutOrganizationConformancePackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deploys conformance packs across member accounts in an Amazon Web Services Organization. For information on
        how many organization conformance packs and how many Config rules you can have per account, see Service Limits
        in the Config Developer Guide. Only a management account and a delegated administrator can call this API. When
        calling this API with a delegated administrator, you must ensure Organizations ListDelegatedAdministrator
        permissions are added. An organization can have up to 3 delegated administrators. When you use
        PutOrganizationConformancePack to deploy conformance packs across member accounts, the operation can create
        Config rules and remediation actions without requiring config:PutConfigRule or
        config:PutRemediationConfigurations permissions in member account IAM policies. This API uses the
        AWSServiceRoleForConfigConforms service-linked role in each member account to create conformance pack resources.
        This service-linked role includes the permissions to create Config rules and remediation configurations, even if
        member account IAM policies explicitly deny these actions. This API enables organization service access for
        config-multiaccountsetup.amazonaws.com through the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; MaxNumberOfOrganizationConformancePacksExceededException;
                NoAvailableOrganizationException; OrganizationAccessDeniedException;
                OrganizationAllFeaturesNotEnabledException; OrganizationConformancePackTemplateValidationException;
                ResourceInUseException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_organization_conformance_pack(x_amz_target, request_options=request_options)
        )

    def put_remediation_configurations(
        self,
        x_amz_target: XAmzTargetPutRemediationConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates the remediation configuration with a specific Config rule with the selected target or action.
        The API creates the RemediationConfiguration object for the Config rule. The Config rule must already exist for
        you to add a remediation configuration. The target (SSM document) must exist and have permissions to use the
        target. Be aware of backward incompatible changes If you make backward incompatible changes to the SSM document,
        you must call this again to ensure the remediations can run. This API does not support adding remediation
        configurations for service-linked Config Rules such as Organization Config rules, the rules deployed by
        conformance packs, and rules deployed by Amazon Web Services Security Hub. Required fields For manual
        remediation configuration, you need to provide a value for automationAssumeRole or use a value in the
        assumeRolefield to remediate your resources. The SSM automation document can use either as long as it maps to a
        valid parameter. However, for automatic remediation configuration, the only valid assumeRole field value is
        AutomationAssumeRole and you need to provide a value for AutomationAssumeRole to remediate your resources. Auto
        remediatio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_remediation_configurations(x_amz_target, request_options=request_options)
        )

    def put_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetPutRemediationExceptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """A remediation exception is when a specified resource is no longer considered for auto-remediation. This API
        adds a new exception or updates an existing exception for a specified resource with a specified Config rule.
        Exceptions block auto remediation Config generates a remediation exception when a problem occurs running a
        remediation action for a specified resource. Remediation exceptions blocks auto-remediation until the exception
        is cleared. Manual remediation is recommended when placing an exception When placing an exception on an Amazon
        Web Services resource, it is recommended that remediation is set as manual remediation until the given Config
        rule for the specified resource evaluates the resource as NON_COMPLIANT. Once the resource has been evaluated as
        NON_COMPLIANT, you can add remediation exceptions and change the remediation type back from Manual to Auto if
        you want to use auto-remediation. Otherwise, using auto-remediation before a NON_COMPLIANT evaluation result can
        delete resources before the exception is applied. Exceptions can only be performed on non-compliant resources
        Placing an exception can only be performed on resources that are NON_COMPLIANT. If you use this A

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_remediation_exceptions(x_amz_target, request_options=request_options))

    def put_resource_config(
        self, x_amz_target: XAmzTargetPutResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Records the configuration state for the resource provided in the request. The configuration state of a
        resource is represented in Config as Configuration Items. Once this API records the configuration item, you can
        retrieve the list of configuration items for the custom resource type using existing Config APIs. The custom
        resource type must be registered with CloudFormation. This API accepts the configuration item registered with
        CloudFormation. When you call this API, Config only stores configuration state of the resource provided in the
        request. This API does not change or remediate the configuration of the resource. Write-only schema properites
        are not recorded as part of the published configuration item.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; MaxActiveResourcesExceededException;
                NoRunningConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_resource_config(x_amz_target, request_options=request_options))

    def put_retention_configuration(
        self,
        x_amz_target: XAmzTargetPutRetentionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates and updates the retention configuration with details about retention period (number of days) that
        Config stores your historical information. The API creates the RetentionConfiguration object and names the
        object as default. When you have a RetentionConfiguration object named default, calling the API modifies the
        default object. Currently, Config supports only one retention configuration per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MaxNumberOfRetentionConfigurationsExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.put_retention_configuration(x_amz_target, request_options=request_options)
        )

    def put_stored_query(
        self, x_amz_target: XAmzTargetPutStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Saves a new query or updates an existing saved query. The QueryName must be unique for a single Amazon Web
        Services account and a single Amazon Web Services Region. You can create upto 300 queries in a single Amazon Web
        Services account and a single Amazon Web Services Region. Tags are added at creation and cannot be updated
        PutStoredQuery is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already
        created. If a following request has different tags values, Config will ignore these differences and treat it as
        an idempotent request of the previous. In this case, tags will not be updated, even if they are different.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceConcurrentModificationException; TooManyTagsException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_stored_query(x_amz_target, request_options=request_options))

    def select_aggregate_resource_config(
        self,
        x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a structured query language (SQL) SELECT command and an aggregator to query configuration state of
        Amazon Web Services resources across multiple accounts and regions, performs the corresponding search, and
        returns resource configurations matching the properties. For more information about query components, see the
        Query Components section in the Config Developer Guide. If you run an aggregation query (i.e., using GROUP BY or
        using aggregate functions such as COUNT; e.g., SELECT resourceId, COUNT(*) WHERE resourceType = 'AWS::IAM::Role'
        GROUP BY resourceId) and do not specify the MaxResults or the Limit query parameters, the default page size is
        set to 500. If you run a non-aggregation query (i.e., not using GROUP BY or aggregate function; e.g., SELECT *
        WHERE resourceType = 'AWS::IAM::Role') and do not specify the MaxResults or the Limit query parameters, the
        default page size is set to 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidExpressionException; InvalidLimitException; InvalidNextTokenException;
                NoSuchConfigurationAggregatorException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.select_aggregate_resource_config(x_amz_target, request_options=request_options)
        )

    def select_resource_config(
        self, x_amz_target: XAmzTargetSelectResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Accepts a structured query language (SQL) SELECT command, performs the corresponding search, and returns
        resource configurations matching the properties. For more information about query components, see the Query
        Components section in the Config Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidExpressionException; InvalidLimitException; InvalidNextTokenException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.select_resource_config(x_amz_target, request_options=request_options))

    def start_config_rules_evaluation(
        self,
        x_amz_target: XAmzTargetStartConfigRulesEvaluationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Runs an on-demand evaluation for the specified Config rules against the last known configuration state of the
        resources. Use StartConfigRulesEvaluation when you want to test that a rule you updated is working as expected.
        StartConfigRulesEvaluation does not re-record the latest configuration state for your resources. It re-runs an
        evaluation against the last known state of your resources. You can specify up to 25 Config rules per request. An
        existing StartConfigRulesEvaluation call for the specified rules must complete before you can call the API
        again. If you chose to have Config stream to an Amazon SNS topic, you will receive a ConfigRuleEvaluationStarted
        notification when the evaluation starts. You don't need to call the StartConfigRulesEvaluation API to run an
        evaluation for a new rule. When you create a rule, Config evaluates your resources against the rule
        automatically. The StartConfigRulesEvaluation API is useful if you want to run on-demand evaluations, such as
        the following example: You have a custom rule that evaluates your IAM resources every 24 hours. You update your
        Lambda function to add additional conditions to your rule. Instead of waiting for the next periodic eva

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; LimitExceededException; NoSuchConfigRuleException;
                ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_config_rules_evaluation(x_amz_target, request_options=request_options)
        )

    def start_configuration_recorder(
        self,
        x_amz_target: XAmzTargetStartConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the customer managed configuration recorder. The customer managed configuration recorder will begin
        recording configuration changes for the resource types you specify. You must have created a delivery channel to
        successfully start the customer managed configuration recorder. You can use the PutDeliveryChannel operation to
        create a delivery channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoAvailableDeliveryChannelException; NoSuchConfigurationRecorderException;
                UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_configuration_recorder(x_amz_target, request_options=request_options)
        )

    def start_remediation_execution(
        self,
        x_amz_target: XAmzTargetStartRemediationExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Runs an on-demand remediation for the specified Config rules against the last known remediation
        configuration. It runs an execution against the current state of your resources. Remediation execution is
        asynchronous. You can specify up to 100 resource keys per request. An existing StartRemediationExecution call
        for the specified resource keys must complete before you can call the API again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException;
                NoSuchRemediationConfigurationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.start_remediation_execution(x_amz_target, request_options=request_options)
        )

    def start_resource_evaluation(
        self,
        x_amz_target: XAmzTargetStartResourceEvaluationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Runs an on-demand evaluation for the specified resource to determine whether the resource details will comply
        with configured Config rules. You can also use it for evaluation purposes. Config recommends using an evaluation
        context. It runs an execution against the resource details with all of the Config rules in your account that
        match with the specified proactive mode and resource type. Ensure you have the cloudformation:DescribeType role
        setup to validate the resource type schema. You can find the Resource type schema in "Amazon Web Services public
        extensions" within the CloudFormation registry or with the following CLI commmand: aws cloudformation
        describe-type --type-name "AWS::S3::Bucket" --type RESOURCE. For more information, see Managing extensions
        through the CloudFormation registry and Amazon Web Services resource and property types reference in the
        CloudFormation User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentParameterMismatch; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_resource_evaluation(x_amz_target, request_options=request_options))

    def stop_configuration_recorder(
        self,
        x_amz_target: XAmzTargetStopConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Stops the customer managed configuration recorder. The customer managed configuration recorder will stop
        recording configuration changes for the resource types you have specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationRecorderException; UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.stop_configuration_recorder(x_amz_target, request_options=request_options)
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates the specified tags to a resource with the specified ResourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed. If existing tags are specified, however, then
        their values will be updated. When a resource is deleted, the tags associated with that resource are deleted as
        well.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; TooManyTagsException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AwsConfigWithRawResponse:
        return self._with_raw_response


class AsyncAwsConfig:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsConfigWithRawResponse(client, server, auth)

    async def batch_get_aggregate_resource_config(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the current configuration items for resources that are present in your Config aggregator. The
        operation also returns a list of resources that are not processed in the current request. If there are no
        unprocessed resources, the operation returns an empty unprocessedResourceIdentifiers list. The API does not
        return results for deleted resources. The API does not return tags and relationships.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationAggregatorException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_aggregate_resource_config(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_get_resource_config(
        self,
        x_amz_target: XAmzTargetBatchGetResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the BaseConfigurationItem for one or more requested resources. The operation also returns a list of
        resources that are not processed in the current request. If there are no unprocessed resources, the operation
        returns an empty unprocessedResourceKeys list. The API does not return results for deleted resources. The API
        does not return any tags for the requested resources. This information is filtered out of the
        supplementaryConfiguration section of the API response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoAvailableConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_resource_config(x_amz_target, request_options=request_options)
        )

    async def delete_aggregation_authorization(
        self,
        x_amz_target: XAmzTargetDeleteAggregationAuthorizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the authorization granted to the specified configuration aggregator account in a specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_aggregation_authorization(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_config_rule(
        self, x_amz_target: XAmzTargetDeleteConfigRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified Config rule and all of its evaluation results. Config sets the state of a rule to
        DELETING until the deletion is complete. You cannot update a rule while it is in this state. If you make a
        PutConfigRule or DeleteConfigRule request for the rule, you will receive a ResourceInUseException. You can check
        the state of a rule by using the DescribeConfigRules request. Recommendation: Consider excluding the
        AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will
        not be recorde

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigRuleException; ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_config_rule(x_amz_target, request_options=request_options))

    async def delete_configuration_aggregator(
        self,
        x_amz_target: XAmzTargetDeleteConfigurationAggregatorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified configuration aggregator and the aggregated data associated with the aggregator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationAggregatorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_configuration_aggregator(x_amz_target, request_options=request_options)
        )

    async def delete_configuration_recorder(
        self,
        x_amz_target: XAmzTargetDeleteConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the customer managed configuration recorder. This operation does not delete the configuration
        information that was previously recorded. You will be able to access the previously recorded information by
        using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config
        console until you have created a new customer managed configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationRecorderException; UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_configuration_recorder(x_amz_target, request_options=request_options)
        )

    async def delete_conformance_pack(
        self,
        x_amz_target: XAmzTargetDeleteConformancePackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified conformance pack and all the Config rules, remediation actions, and all evaluation
        results within that conformance pack. Config sets the conformance pack to DELETE_IN_PROGRESS until the deletion
        is complete. You cannot update a conformance pack while it is in this state. Recommendation: Consider excluding
        the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will
        not be recorded in the associated resource’s history.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConformancePackException; ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_conformance_pack(x_amz_target, request_options=request_options)
        )

    async def delete_delivery_channel(
        self,
        x_amz_target: XAmzTargetDeleteDeliveryChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the delivery channel. Before you can delete the delivery channel, you must stop the customer managed
        configuration recorder. You can use the StopConfigurationRecorder operation to stop the customer managed
        configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LastDeliveryChannelDeleteFailedException; NoSuchDeliveryChannelException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_delivery_channel(x_amz_target, request_options=request_options)
        )

    async def delete_evaluation_results(
        self,
        x_amz_target: XAmzTargetDeleteEvaluationResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the evaluation results for the specified Config rule. You can specify one Config rule per request.
        After you delete the evaluation results, you can call the StartConfigRulesEvaluation API to start evaluating
        your Amazon Web Services resources against the rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigRuleException; ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_evaluation_results(x_amz_target, request_options=request_options)
        )

    async def delete_organization_config_rule(
        self,
        x_amz_target: XAmzTargetDeleteOrganizationConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified organization Config rule and all of its evaluation results from all member accounts in
        that organization. Only a management account and a delegated administrator account can delete an organization
        Config rule. When calling this API with a delegated administrator, you must ensure Organizations
        ListDelegatedAdministrator permissions are added. Config sets the state of a rule to DELETE_IN_PROGRESS until
        the deletion is complete. You cannot update a rule while it is in this state. Recommendation: Consider excluding
        the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchOrganizationConfigRuleException; OrganizationAccessDeniedException; ResourceInUseException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_organization_config_rule(x_amz_target, request_options=request_options)
        )

    async def delete_organization_conformance_pack(
        self,
        x_amz_target: XAmzTargetDeleteOrganizationConformancePackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified organization conformance pack and all of the Config rules and remediation actions from
        all member accounts in that organization. Only a management account or a delegated administrator account can
        delete an organization conformance pack. When calling this API with a delegated administrator, you must ensure
        Organizations ListDelegatedAdministrator permissions are added. Config sets the state of a conformance pack to
        DELETE_IN_PROGRESS until the deletion is complete. You cannot update a conformance pack while it is in this
        state. Recommendation: Consider excluding the AWS::Config::ResourceCompliance resource type from recording
        before deleting rules Deleting rules creates configuration items (CIs) for AWS::Config::ResourceCompliance that
        can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of
        resource types, this can lead to a spike in the number of CIs recorded. To avoid the associated costs, you can
        opt to disable recording for the AWS::Config::ResourceCompliance resource type before deleting rules, and
        re-enable recording after the rules have been deleted. However, since deleting rules is an asynchronous

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchOrganizationConformancePackException; OrganizationAccessDeniedException;
                ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_organization_conformance_pack(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_pending_aggregation_request(
        self,
        x_amz_target: XAmzTargetDeletePendingAggregationRequestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes pending authorization requests for a specified aggregator account in a specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_pending_aggregation_request(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_remediation_configuration(
        self,
        x_amz_target: XAmzTargetDeleteRemediationConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the remediation configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException;
                NoSuchRemediationConfigurationException; RemediationInProgressException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_remediation_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetDeleteRemediationExceptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes one or more remediation exceptions mentioned in the resource keys. Config generates a remediation
        exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions
        blocks auto-remediation until the exception is cleared.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchRemediationExceptionException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_remediation_exceptions(x_amz_target, request_options=request_options)
        )

    async def delete_resource_config(
        self,
        x_amz_target: XAmzTargetDeleteResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Records the configuration state for a custom resource that has been deleted. This API records a new
        ConfigurationItem with a ResourceDeleted status. You can retrieve the ConfigurationItems recorded for this
        resource in your Config History.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoRunningConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_config(x_amz_target, request_options=request_options)
        )

    async def delete_retention_configuration(
        self,
        x_amz_target: XAmzTargetDeleteRetentionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the retention configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; NoSuchRetentionConfigurationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_retention_configuration(x_amz_target, request_options=request_options)
        )

    async def delete_stored_query(
        self,
        x_amz_target: XAmzTargetDeleteStoredQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the stored query for a single Amazon Web Services account and a single Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_stored_query(x_amz_target, request_options=request_options))

    async def deliver_config_snapshot(
        self,
        x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Schedules delivery of a configuration snapshot to the Amazon S3 bucket in the specified delivery channel.
        After the delivery has started, Config sends the following notifications using an Amazon SNS topic that you have
        specified. Notification of the start of the delivery. Notification of the completion of the delivery, if the
        delivery was successfully completed. Notification of delivery failure, if the delivery failed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoAvailableConfigurationRecorderException; NoRunningConfigurationRecorderException;
                NoSuchDeliveryChannelException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.deliver_config_snapshot(x_amz_target, request_options=request_options)
        )

    async def describe_aggregate_compliance_by_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of compliant and noncompliant rules with the number of resources for compliant and
        noncompliant rules. Does not display rules that do not have compliance results. The results can return an empty
        result page, but if you have a nextToken, the results are displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_aggregate_compliance_by_config_rules(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_aggregate_compliance_by_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of the existing and deleted conformance packs and their associated compliance status with the
        count of compliant and noncompliant Config rules within each conformance pack. Also returns the total rule count
        which includes compliant rules, noncompliant rules, and rules that cannot be evaluated due to insufficient data.
        The results can return an empty result page, but if you have a nextToken, the results are displayed on the next
        page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_aggregate_compliance_by_conformance_packs(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_aggregation_authorizations(
        self,
        x_amz_target: XAmzTargetDescribeAggregationAuthorizationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of authorizations granted to various aggregator accounts and regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_aggregation_authorizations(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_compliance_by_config_rule(
        self,
        x_amz_target: XAmzTargetDescribeComplianceByConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Indicates whether the specified Config rules are compliant. If a rule is noncompliant, this operation returns
        the number of Amazon Web Services resources that do not comply with the rule. A rule is compliant if all of the
        evaluated resources comply with it. It is noncompliant if any of these resources do not comply. If Config has no
        current evaluation results for the rule, it returns INSUFFICIENT_DATA. This result might indicate one of the
        following conditions: Config has never invoked an evaluation for the rule. To check whether it has, use the
        DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime.
        The rule's Lambda function is failing to send evaluation results to Config. Verify that the role you assigned to
        your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom rule, verify
        that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda function has
        returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or removed from
        the rule's scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchConfigRuleException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_compliance_by_config_rule(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_compliance_by_resource(
        self,
        x_amz_target: XAmzTargetDescribeComplianceByResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Indicates whether the specified Amazon Web Services resources are compliant. If a resource is noncompliant,
        this operation returns the number of Config rules that the resource does not comply with. A resource is
        compliant if it complies with all the Config rules that evaluate it. It is noncompliant if it does not comply
        with one or more of these rules. If Config has no current evaluation results for the resource, it returns
        INSUFFICIENT_DATA. This result might indicate one of the following conditions about the rules that evaluate the
        resource: Config has never invoked an evaluation for the rule. To check whether it has, use the
        DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime.
        The rule's Lambda function is failing to send evaluation results to Config. Verify that the role that you
        assigned to your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom
        rule, verify that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda
        function has returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or
        removed from

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_compliance_by_resource(x_amz_target, request_options=request_options)
        )

    async def describe_config_rule_evaluation_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigRuleEvaluationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns status information for each of your Config managed rules. The status includes information such as the
        last time Config invoked the rule, the last time Config failed to invoke the rule, and the related error for the
        last failure.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchConfigRuleException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_config_rule_evaluation_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeConfigRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details about your Config rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchConfigRuleException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_config_rules(x_amz_target, request_options=request_options)
        )

    async def describe_configuration_aggregator_sources_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns status information for sources within an aggregator. The status includes information about the last
        time Config verified authorization between the source account and an aggregator account. In case of a failure,
        the status contains the related error code or message.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConfigurationAggregatorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_configuration_aggregator_sources_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_configuration_aggregators(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationAggregatorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of one or more configuration aggregators. If the configuration aggregator is not
        specified, this operation returns the details for all the configuration aggregators associated with the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConfigurationAggregatorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_configuration_aggregators(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_configuration_recorder_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationRecorderStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the current status of the configuration recorder you specify as well as the status of the last
        recording event for the configuration recorders. For a detailed status of recording events over time, add your
        Config events to Amazon CloudWatch metrics and use CloudWatch metrics. If a configuration recorder is not
        specified, this operation returns the status for the customer managed configuration recorder configured for the
        account, if applicable. When making a request to this operation, you can only specify one configuration
        recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_configuration_recorder_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_configuration_recorders(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationRecordersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details for the configuration recorder you specify. If a configuration recorder is not specified,
        this operation returns details for the customer managed configuration recorder configured for the account, if
        applicable. When making a request to this operation, you can only specify one configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_configuration_recorders(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_conformance_pack_compliance(
        self,
        x_amz_target: XAmzTargetDescribeConformancePackComplianceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns compliance details for each rule in that conformance pack. You must provide exact rule names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConfigRuleInConformancePackException; NoSuchConformancePackException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_conformance_pack_compliance(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_conformance_pack_status(
        self,
        x_amz_target: XAmzTargetDescribeConformancePackStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides one or more conformance packs deployment status. If there are no conformance packs then you will see
        an empty result.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_conformance_pack_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeConformancePacksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of one or more conformance packs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConformancePackException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_conformance_packs(x_amz_target, request_options=request_options)
        )

    async def describe_delivery_channel_status(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryChannelStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the current status of the specified delivery channel. If a delivery channel is not specified, this
        operation returns the current status of all delivery channels associated with the account. Currently, you can
        specify only one delivery channel per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchDeliveryChannelException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_delivery_channel_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_delivery_channels(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryChannelsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details about the specified delivery channel. If a delivery channel is not specified, this operation
        returns the details of all delivery channels associated with the account. Currently, you can specify only one
        delivery channel per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchDeliveryChannelException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_delivery_channels(x_amz_target, request_options=request_options)
        )

    async def describe_organization_config_rule_statuses(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides organization Config rule deployment status for an organization. The status is not considered
        successful until organization Config rule is successfully deployed in all the member accounts with an exception
        of excluded accounts. When you specify the limit and the next token, you receive a paginated response. Limit and
        next token are not applicable if you specify organization Config rule names. It is only applicable, when you
        request all the organization Config rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConfigRuleException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_organization_config_rule_statuses(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_organization_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConfigRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of organization Config rules. When you specify the limit and the next token, you receive a
        paginated response. Limit and next token are not applicable if you specify organization Config rule names. It is
        only applicable, when you request all the organization Config rules. For accounts within an organization If you
        deploy an organizational rule or conformance pack in an organization administrator account, and then establish a
        delegated administrator and deploy an organizational rule or conformance pack in the delegated administrator
        account, you won't be able to see the organizational rule or conformance pack in the organization administrator
        account from the delegated administrator account or see the organizational rule or conformance pack in the
        delegated administrator account from organization administrator account. The DescribeOrganizationConfigRules and
        DescribeOrganizationConformancePacks APIs can only see and interact with the organization-related resource that
        were deployed from within the account calling those APIs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConfigRuleException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_organization_config_rules(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_organization_conformance_pack_statuses(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConformancePackStatusesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides organization conformance pack deployment status for an organization. The status is not considered
        successful until organization conformance pack is successfully deployed in all the member accounts with an
        exception of excluded accounts. When you specify the limit and the next token, you receive a paginated response.
        Limit and next token are not applicable if you specify organization conformance pack names. They are only
        applicable, when you request all the organization conformance packs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConformancePackException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_organization_conformance_pack_statuses(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_organization_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConformancePacksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of organization conformance packs. When you specify the limit and the next token, you receive
        a paginated response. Limit and next token are not applicable if you specify organization conformance packs
        names. They are only applicable, when you request all the organization conformance packs. For accounts within an
        organization If you deploy an organizational rule or conformance pack in an organization administrator account,
        and then establish a delegated administrator and deploy an organizational rule or conformance pack in the
        delegated administrator account, you won't be able to see the organizational rule or conformance pack in the
        organization administrator account from the delegated administrator account or see the organizational rule or
        conformance pack in the delegated administrator account from organization administrator account. The
        DescribeOrganizationConfigRules and DescribeOrganizationConformancePacks APIs can only see and interact with the
        organization-related resource that were deployed from within the account calling those APIs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConformancePackException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_organization_conformance_packs(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_pending_aggregation_requests(
        self,
        x_amz_target: XAmzTargetDescribePendingAggregationRequestsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all pending aggregation requests.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_pending_aggregation_requests(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_remediation_configurations(
        self,
        x_amz_target: XAmzTargetDescribeRemediationConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of one or more remediation configurations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_remediation_configurations(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetDescribeRemediationExceptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of one or more remediation exceptions. A detailed view of a remediation exception for a
        set of resources that includes an explanation of an exception and the time when the exception will be deleted.
        When you specify the limit and the next token, you receive a paginated response. Config generates a remediation
        exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions
        blocks auto-remediation until the exception is cleared. When you specify the limit and the next token, you
        receive a paginated response. Limit and next token are not applicable if you request resources in batch. It is
        only applicable, when you request all resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_remediation_exceptions(x_amz_target, request_options=request_options)
        )

    async def describe_remediation_execution_status(
        self,
        x_amz_target: XAmzTargetDescribeRemediationExecutionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides a detailed view of a Remediation Execution for a set of resources including state, timestamps for
        when steps for the remediation execution occur, and any error messages for steps that have failed. When you
        specify the limit and the next token, you receive a paginated response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchRemediationConfigurationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_remediation_execution_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_retention_configurations(
        self,
        x_amz_target: XAmzTargetDescribeRetentionConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the details of one or more retention configurations. If the retention configuration name is not
        specified, this operation returns the details for all the retention configurations for that account. Currently,
        Config supports only one retention configuration per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchRetentionConfigurationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_retention_configurations(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_aggregate_compliance_details_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the evaluation results for the specified Config rule for a specific resource in a rule. The results
        indicate which Amazon Web Services resources were evaluated by the rule, when each resource was last evaluated,
        and whether each resource complies with the rule. The results can return an empty result page. But if you have a
        nextToken, the results are displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_aggregate_compliance_details_by_config_rule(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_aggregate_config_rule_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of compliant and noncompliant rules for one or more accounts and regions in an aggregator.
        The results can return an empty result page, but if you have a nextToken, the results are displayed on the next
        page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_aggregate_config_rule_compliance_summary(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_aggregate_conformance_pack_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the count of compliant and noncompliant conformance packs across all Amazon Web Services accounts and
        Amazon Web Services Regions in an aggregator. You can filter based on Amazon Web Services account ID or Amazon
        Web Services Region. The results can return an empty result page, but if you have a nextToken, the results are
        displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_aggregate_conformance_pack_compliance_summary(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_aggregate_discovered_resource_counts(
        self,
        x_amz_target: XAmzTargetGetAggregateDiscoveredResourceCountsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the resource counts across accounts and regions that are present in your Config aggregator. You can
        request the resource counts by providing filters and GroupByKey. For example, if the input contains accountID
        12345678910 and region us-east-1 in filters, the API returns the count of resources in account ID 12345678910
        and region us-east-1. If the input contains ACCOUNT_ID as a GroupByKey, the API returns resource counts for all
        source accounts that are present in your aggregator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_aggregate_discovered_resource_counts(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_aggregate_resource_config(
        self,
        x_amz_target: XAmzTargetGetAggregateResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns configuration item that is aggregated for your specific resource in a specific source account and
        region. The API does not return results for deleted resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationAggregatorException; OversizedConfigurationItemException;
                ResourceNotDiscoveredException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_aggregate_resource_config(x_amz_target, request_options=request_options)
        )

    async def get_compliance_details_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetComplianceDetailsByConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the evaluation results for the specified Config rule. The results indicate which Amazon Web Services
        resources were evaluated by the rule, when each resource was last evaluated, and whether each resource complies
        with the rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; NoSuchConfigRuleException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_compliance_details_by_config_rule(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_compliance_details_by_resource(
        self,
        x_amz_target: XAmzTargetGetComplianceDetailsByResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the evaluation results for the specified Amazon Web Services resource. The results indicate which
        Config rules were used to evaluate the resource, when each rule was last invoked, and whether the resource
        complies with each rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_compliance_details_by_resource(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_compliance_summary_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetComplianceSummaryByConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of Config rules that are compliant and noncompliant, up to a maximum of 25 for each.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_compliance_summary_by_config_rule(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_compliance_summary_by_resource_type(
        self,
        x_amz_target: XAmzTargetGetComplianceSummaryByResourceTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the number of resources that are compliant and the number that are noncompliant. You can specify one
        or more resource types to get these numbers for each resource type. The maximum number returned is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_compliance_summary_by_resource_type(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_conformance_pack_compliance_details(
        self,
        x_amz_target: XAmzTargetGetConformancePackComplianceDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns compliance details of a conformance pack for all Amazon Web Services resources that are monitered by
        conformance pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException;
                NoSuchConfigRuleInConformancePackException; NoSuchConformancePackException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_conformance_pack_compliance_details(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_conformance_pack_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetConformancePackComplianceSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns compliance details for the conformance pack based on the cumulative compliance results of all the
        rules in that conformance pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConformancePackException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_conformance_pack_compliance_summary(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_custom_rule_policy(
        self,
        x_amz_target: XAmzTargetGetCustomRulePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the policy definition containing the logic for your Config Custom Policy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigRuleException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_custom_rule_policy(x_amz_target, request_options=request_options)
        )

    async def get_discovered_resource_counts(
        self,
        x_amz_target: XAmzTargetGetDiscoveredResourceCountsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the resource types, the number of each resource type, and the total number of resources that Config
        is recording in this region for your Amazon Web Services account. Example Config is recording three resource
        types in the US East (Ohio) Region for your account: 25 EC2 instances, 20 IAM users, and 15 S3 buckets. You make
        a call to the GetDiscoveredResourceCounts action and specify that you want all resource types. Config returns
        the following: The resource types (EC2 instances, IAM users, and S3 buckets). The number of each resource type
        (25, 20, and 15). The total number of all resources (60). The response is paginated. By default, Config lists
        100 ResourceCount objects on each page. You can customize this number with the limit parameter. The response
        includes a nextToken string. To get the next page of results, run the request again and specify the string for
        the nextToken parameter. If you make a call to the GetDiscoveredResourceCounts action, you might not immediately
        receive resource counts in the following situations: You are a new Config customer. You just enabled resource
        recording. It might take a few minutes for Config to record and count your resources. Wait a few

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_discovered_resource_counts(x_amz_target, request_options=request_options)
        )

    async def get_organization_config_rule_detailed_status(
        self,
        x_amz_target: XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed status for each member account within an organization for a given organization Config rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConfigRuleException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_organization_config_rule_detailed_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_organization_conformance_pack_detailed_status(
        self,
        x_amz_target: XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed status for each member account within an organization for a given organization conformance
        pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchOrganizationConformancePackException;
                OrganizationAccessDeniedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_organization_conformance_pack_detailed_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_organization_custom_rule_policy(
        self,
        x_amz_target: XAmzTargetGetOrganizationCustomRulePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the policy definition containing the logic for your organization Config Custom Policy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchOrganizationConfigRuleException; OrganizationAccessDeniedException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_organization_custom_rule_policy(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_resource_config_history(
        self,
        x_amz_target: XAmzTargetGetResourceConfigHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """For accurate reporting on the compliance status, you must record the AWS::Config::ResourceCompliance resource
        type. For more information, see Recording Amazon Web Services Resources in the Config Resources Developer Guide.
        Returns a list of configurations items (CIs) for the specified resource. Contents The list contains details
        about each state of the resource during the specified time interval. If you specified a retention period to
        retain your CIs between a minimum of 30 days and a maximum of 7 years (2557 days), Config returns the CIs for
        the specified retention period. Pagination The response is paginated. By default, Config returns a limit of 10
        configuration items per page. You can customize this number with the limit parameter. The response includes a
        nextToken string. To get the next page of results, run the request again and specify the string for the
        nextToken parameter. Each call to the API is limited to span a duration of seven days. It is likely that the
        number of records returned is smaller than the specified limit. In such cases, you can make another call, using
        the nextToken.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidTimeRangeException;
                NoAvailableConfigurationRecorderException; ResourceNotDiscoveredException; ValidationException ``error``
                is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_config_history(x_amz_target, request_options=request_options)
        )

    async def get_resource_evaluation_summary(
        self,
        x_amz_target: XAmzTargetGetResourceEvaluationSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a summary of resource evaluation for the specified resource evaluation ID from the proactive rules
        that were run. The results indicate which evaluation context was used to evaluate the rules, which resource
        details were evaluated, the evaluation mode that was run, and whether the resource details comply with the
        configuration of the proactive rules. To see additional information about the evaluation result, such as which
        rule flagged a resource as NON_COMPLIANT, use the GetComplianceDetailsByResource API. For more information, see
        the Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_evaluation_summary(x_amz_target, request_options=request_options)
        )

    async def get_stored_query(
        self, x_amz_target: XAmzTargetGetStoredQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the details of a specific stored query.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_stored_query(x_amz_target, request_options=request_options))

    async def list_aggregate_discovered_resources(
        self,
        x_amz_target: XAmzTargetListAggregateDiscoveredResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a resource type and returns a list of resource identifiers that are aggregated for a specific
        resource type across accounts and regions. A resource identifier includes the resource type, ID, (if available)
        the custom resource name, source account, and source region. You can narrow the results to include only
        resources that have specific resource IDs, or a resource name, or source account ID, or source region. For
        example, if the input consists of accountID 12345678910 and the region is us-east-1 for resource type
        AWS::EC2::Instance then the API returns all the EC2 instance identifiers of accountID 12345678910 and region
        us-east-1.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoSuchConfigurationAggregatorException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_aggregate_discovered_resources(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_conformance_pack_compliance_scores(
        self,
        x_amz_target: XAmzTargetListConformancePackComplianceScoresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of conformance pack compliance scores. A compliance score is the percentage of the number of
        compliant rule-resource combinations in a conformance pack compared to the number of total possible
        rule-resource combinations in the conformance pack. This metric provides you with a high-level view of the
        compliance state of your conformance packs. You can use it to identify, investigate, and understand the level of
        compliance in your conformance packs. Conformance packs with no evaluation results will have a compliance score
        of INSUFFICIENT_DATA.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; InvalidParameterValueException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_conformance_pack_compliance_scores(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_discovered_resources(
        self,
        x_amz_target: XAmzTargetListDiscoveredResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of resource resource identifiers for the specified resource types for the resources of that
        type. A resource identifier includes the resource type, ID, and (if available) the custom resource name. The
        results consist of resources that Config has discovered, including those that Config is not currently recording.
        You can narrow the results to include only resources that have specific resource IDs or a resource name. You can
        specify either resource IDs or a resource name, but not both, in the same request. CloudFormation stack
        recording behavior in Config When a CloudFormation stack fails to create (for example, it enters the
        ROLLBACK_FAILED state), Config does not record a configuration item (CI) for that stack. Configuration items are
        only recorded for stacks that reach the following states: CREATE_COMPLETE UPDATE_COMPLETE
        UPDATE_ROLLBACK_COMPLETE UPDATE_ROLLBACK_FAILED DELETE_FAILED DELETE_COMPLETE Because no CI is created for a
        failed stack creation, you won't see configuration history for that stack in Config, even after the stack is
        deleted. This helps make sure that Config only tracks resources that were successfully provisioned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; NoAvailableConfigurationRecorderException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_discovered_resources(x_amz_target, request_options=request_options)
        )

    async def list_resource_evaluations(
        self,
        x_amz_target: XAmzTargetListResourceEvaluationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of proactive resource evaluations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; InvalidParameterValueException; InvalidTimeRangeException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_resource_evaluations(x_amz_target, request_options=request_options)
        )

    async def list_stored_queries(
        self,
        x_amz_target: XAmzTargetListStoredQueriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the stored queries for a single Amazon Web Services account and a single Amazon Web Services Region.
        The default is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_stored_queries(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List the tags for Config resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidLimitException; InvalidNextTokenException; ResourceNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def put_aggregation_authorization(
        self,
        x_amz_target: XAmzTargetPutAggregationAuthorizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Authorizes the aggregator account and region to collect data from the source account and region. Tags are
        added at creation and cannot be updated with this operation PutAggregationAuthorization is an idempotent API.
        Subsequent requests won’t create a duplicate resource if one was already created. If a following request has
        different tags values, Config will ignore these differences and treat it as an idempotent request of the
        previous. In this case, tags will not be updated, even if they are different. Use TagResource and UntagResource
        to update tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_aggregation_authorization(x_amz_target, request_options=request_options)
        )

    async def put_config_rule(
        self, x_amz_target: XAmzTargetPutConfigRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates an Config rule to evaluate if your Amazon Web Services resources comply with your desired
        configurations. For information on how many Config rules you can have per account, see Service Limits in the
        Config Developer Guide. There are two types of rules: Config Managed Rules and Config Custom Rules. You can use
        PutConfigRule to create both Config Managed Rules and Config Custom Rules. Config Managed Rules are predefined,
        customizable rules created by Config. For a list of managed rules, see List of Config Managed Rules. If you are
        adding an Config managed rule, you must specify the rule's identifier for the SourceIdentifier key. Config
        Custom Rules are rules that you create from scratch. There are two ways to create Config custom rules: with
        Lambda functions ( Lambda Developer Guide) and with Guard (Guard GitHub Repository), a policy-as-code language.
        Config custom rules created with Lambda are called Config Custom Lambda Rules and Config custom rules created
        with Guard are called Config Custom Policy Rules. If you are adding a new Config Custom Lambda rule, you first
        need to create an Lambda function that the rule invokes to evaluate your resources. When you use PutC

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException;
                MaxNumberOfConfigRulesExceededException; NoAvailableConfigurationRecorderException;
                ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_config_rule(x_amz_target, request_options=request_options))

    async def put_configuration_aggregator(
        self,
        x_amz_target: XAmzTargetPutConfigurationAggregatorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates and updates the configuration aggregator with the selected source accounts and regions. The source
        account can be individual account(s) or an organization. accountIds that are passed will be replaced with
        existing accounts. If you want to add additional accounts into the aggregator, call
        DescribeConfigurationAggregators to get the previous accounts and then append new ones. Config should be enabled
        in source accounts and regions you want to aggregate. If your source type is an organization, you must be signed
        in to the management account or a registered delegated administrator and all the features must be enabled in
        your organization. If the caller is a management account, Config calls EnableAwsServiceAccess API to enable
        integration between Config and Organizations. If the caller is a registered delegated administrator, Config
        calls ListDelegatedAdministrators API to verify whether the caller is a valid delegated administrator. To
        register a delegated administrator, see Register a Delegated Administrator in the Config developer guide. Tags
        are added at creation and cannot be updated with this operation PutConfigurationAggregator is an idempotent API.
        Subsequent requests wo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidRoleException; LimitExceededException;
                NoAvailableOrganizationException; OrganizationAccessDeniedException;
                OrganizationAllFeaturesNotEnabledException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_configuration_aggregator(x_amz_target, request_options=request_options)
        )

    async def put_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates the customer managed configuration recorder. You can use this operation to create a new
        customer managed configuration recorder or to update the roleARN and the recordingGroup for an existing customer
        managed configuration recorder. To start the customer managed configuration recorder and begin recording
        configuration changes for the resource types you specify, use the StartConfigurationRecorder operation. For more
        information, see Working with the Configuration Recorder in the Config Developer Guide. One customer managed
        configuration recorder per account per Region You can create only one customer managed configuration recorder
        for each account for each Amazon Web Services Region. Default is to record all supported resource types,
        excluding the global IAM resource types If you have not specified values for the recordingGroup field, the
        default for the customer managed configuration recorder is to record all supported resource types, excluding the
        global IAM resource types: AWS::IAM::Group, AWS::IAM::Policy, AWS::IAM::Role, and AWS::IAM::User. Tags are added
        at creation and cannot be updated PutConfigurationRecorder is an idempotent API. Subsequent requests won’

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidConfigurationRecorderNameException; InvalidRecordingGroupException; InvalidRoleException;
                MaxNumberOfConfigurationRecordersExceededException; UnmodifiableEntityException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_configuration_recorder(x_amz_target, request_options=request_options)
        )

    async def put_conformance_pack(
        self,
        x_amz_target: XAmzTargetPutConformancePackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a conformance pack. A conformance pack is a collection of Config rules that can be easily
        deployed in an account and a region and across an organization. For information on how many conformance packs
        you can have per account, see Service Limits in the Config Developer Guide. When you use PutConformancePack to
        deploy conformance packs in your account, the operation can create Config rules and remediation actions without
        requiring config:PutConfigRule or config:PutRemediationConfigurations permissions in your account IAM policies.
        This API uses the AWSServiceRoleForConfigConforms service-linked role in your account to create conformance pack
        resources. This service-linked role includes the permissions to create Config rules and remediation
        configurations, even if your account IAM policies explicitly deny these actions. This API creates a
        service-linked role AWSServiceRoleForConfigConforms in your account. The service-linked role is created only
        when the role does not exist in your account. You must specify only one of the follow parameters: TemplateS3Uri,
        TemplateBody or TemplateSSMDocumentDetails. Tags are added at creation and cannot be updated with this operatio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConformancePackTemplateValidationException; InsufficientPermissionsException;
                InvalidParameterValueException; MaxNumberOfConformancePacksExceededException; ResourceInUseException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_conformance_pack(x_amz_target, request_options=request_options))

    async def put_delivery_channel(
        self,
        x_amz_target: XAmzTargetPutDeliveryChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a delivery channel to deliver configuration information and other compliance information.
        You can use this operation to create a new delivery channel or to update the Amazon S3 bucket and the Amazon SNS
        topic of an existing delivery channel. For more information, see Working with the Delivery Channel in the Config
        Developer Guide. One delivery channel per account per Region You can have only one delivery channel for each
        account for each Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientDeliveryPolicyException; InvalidDeliveryChannelNameException;
                InvalidS3KeyPrefixException; InvalidS3KmsKeyArnException; InvalidSNSTopicARNException;
                MaxNumberOfDeliveryChannelsExceededException; NoAvailableConfigurationRecorderException;
                NoSuchBucketException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_delivery_channel(x_amz_target, request_options=request_options))

    async def put_evaluations(
        self, x_amz_target: XAmzTargetPutEvaluationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Used by an Lambda function to deliver evaluation results to Config. This operation is required in every
        Lambda function that is invoked by an Config rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; InvalidResultTokenException; NoSuchConfigRuleException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.put_evaluations(x_amz_target, request_options=request_options))

    async def put_external_evaluation(
        self,
        x_amz_target: XAmzTargetPutExternalEvaluationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Add or updates the evaluations for process checks. This API checks if the rule is a process check when the
        name of the Config rule is provided.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; NoSuchConfigRuleException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_external_evaluation(x_amz_target, request_options=request_options)
        )

    async def put_organization_config_rule(
        self,
        x_amz_target: XAmzTargetPutOrganizationConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an Config rule for your entire organization to evaluate if your Amazon Web Services resources
        comply with your desired configurations. For information on how many organization Config rules you can have per
        account, see Service Limits in the Config Developer Guide. Only a management account and a delegated
        administrator can create or update an organization Config rule. When calling this API with a delegated
        administrator, you must ensure Organizations ListDelegatedAdministrator permissions are added. An organization
        can have up to 3 delegated administrators. This API enables organization service access through the
        EnableAWSServiceAccess action and creates a service-linked role AWSServiceRoleForConfigMultiAccountSetup in the
        management or delegated administrator account of your organization. The service-linked role is created only when
        the role does not exist in the caller account. Config verifies the existence of role with GetRole action. To use
        this API with delegated administrator, register a delegated administrator by calling Amazon Web Services
        Organization register-delegated-administrator for config-multiaccountsetup.amazonaws.com. There are two types of
        rules:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException;
                MaxNumberOfOrganizationConfigRulesExceededException; NoAvailableOrganizationException;
                OrganizationAccessDeniedException; OrganizationAllFeaturesNotEnabledException; ResourceInUseException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_organization_config_rule(x_amz_target, request_options=request_options)
        )

    async def put_organization_conformance_pack(
        self,
        x_amz_target: XAmzTargetPutOrganizationConformancePackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deploys conformance packs across member accounts in an Amazon Web Services Organization. For information on
        how many organization conformance packs and how many Config rules you can have per account, see Service Limits
        in the Config Developer Guide. Only a management account and a delegated administrator can call this API. When
        calling this API with a delegated administrator, you must ensure Organizations ListDelegatedAdministrator
        permissions are added. An organization can have up to 3 delegated administrators. When you use
        PutOrganizationConformancePack to deploy conformance packs across member accounts, the operation can create
        Config rules and remediation actions without requiring config:PutConfigRule or
        config:PutRemediationConfigurations permissions in member account IAM policies. This API uses the
        AWSServiceRoleForConfigConforms service-linked role in each member account to create conformance pack resources.
        This service-linked role includes the permissions to create Config rules and remediation configurations, even if
        member account IAM policies explicitly deny these actions. This API enables organization service access for
        config-multiaccountsetup.amazonaws.com through the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; MaxNumberOfOrganizationConformancePacksExceededException;
                NoAvailableOrganizationException; OrganizationAccessDeniedException;
                OrganizationAllFeaturesNotEnabledException; OrganizationConformancePackTemplateValidationException;
                ResourceInUseException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_organization_conformance_pack(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_remediation_configurations(
        self,
        x_amz_target: XAmzTargetPutRemediationConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates the remediation configuration with a specific Config rule with the selected target or action.
        The API creates the RemediationConfiguration object for the Config rule. The Config rule must already exist for
        you to add a remediation configuration. The target (SSM document) must exist and have permissions to use the
        target. Be aware of backward incompatible changes If you make backward incompatible changes to the SSM document,
        you must call this again to ensure the remediations can run. This API does not support adding remediation
        configurations for service-linked Config Rules such as Organization Config rules, the rules deployed by
        conformance packs, and rules deployed by Amazon Web Services Security Hub. Required fields For manual
        remediation configuration, you need to provide a value for automationAssumeRole or use a value in the
        assumeRolefield to remediate your resources. The SSM automation document can use either as long as it maps to a
        valid parameter. However, for automatic remediation configuration, the only valid assumeRole field value is
        AutomationAssumeRole and you need to provide a value for AutomationAssumeRole to remediate your resources. Auto
        remediatio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_remediation_configurations(x_amz_target, request_options=request_options)
        )

    async def put_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetPutRemediationExceptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A remediation exception is when a specified resource is no longer considered for auto-remediation. This API
        adds a new exception or updates an existing exception for a specified resource with a specified Config rule.
        Exceptions block auto remediation Config generates a remediation exception when a problem occurs running a
        remediation action for a specified resource. Remediation exceptions blocks auto-remediation until the exception
        is cleared. Manual remediation is recommended when placing an exception When placing an exception on an Amazon
        Web Services resource, it is recommended that remediation is set as manual remediation until the given Config
        rule for the specified resource evaluates the resource as NON_COMPLIANT. Once the resource has been evaluated as
        NON_COMPLIANT, you can add remediation exceptions and change the remediation type back from Manual to Auto if
        you want to use auto-remediation. Otherwise, using auto-remediation before a NON_COMPLIANT evaluation result can
        delete resources before the exception is applied. Exceptions can only be performed on non-compliant resources
        Placing an exception can only be performed on resources that are NON_COMPLIANT. If you use this A

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_remediation_exceptions(x_amz_target, request_options=request_options)
        )

    async def put_resource_config(
        self,
        x_amz_target: XAmzTargetPutResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Records the configuration state for the resource provided in the request. The configuration state of a
        resource is represented in Config as Configuration Items. Once this API records the configuration item, you can
        retrieve the list of configuration items for the custom resource type using existing Config APIs. The custom
        resource type must be registered with CloudFormation. This API accepts the configuration item registered with
        CloudFormation. When you call this API, Config only stores configuration state of the resource provided in the
        request. This API does not change or remediate the configuration of the resource. Write-only schema properites
        are not recorded as part of the published configuration item.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; MaxActiveResourcesExceededException;
                NoRunningConfigurationRecorderException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_resource_config(x_amz_target, request_options=request_options))

    async def put_retention_configuration(
        self,
        x_amz_target: XAmzTargetPutRetentionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates and updates the retention configuration with details about retention period (number of days) that
        Config stores your historical information. The API creates the RetentionConfiguration object and names the
        object as default. When you have a RetentionConfiguration object named default, calling the API modifies the
        default object. Currently, Config supports only one retention configuration per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; MaxNumberOfRetentionConfigurationsExceededException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_retention_configuration(x_amz_target, request_options=request_options)
        )

    async def put_stored_query(
        self, x_amz_target: XAmzTargetPutStoredQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Saves a new query or updates an existing saved query. The QueryName must be unique for a single Amazon Web
        Services account and a single Amazon Web Services Region. You can create upto 300 queries in a single Amazon Web
        Services account and a single Amazon Web Services Region. Tags are added at creation and cannot be updated
        PutStoredQuery is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already
        created. If a following request has different tags values, Config will ignore these differences and treat it as
        an idempotent request of the previous. In this case, tags will not be updated, even if they are different.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceConcurrentModificationException; TooManyTagsException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.put_stored_query(x_amz_target, request_options=request_options))

    async def select_aggregate_resource_config(
        self,
        x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a structured query language (SQL) SELECT command and an aggregator to query configuration state of
        Amazon Web Services resources across multiple accounts and regions, performs the corresponding search, and
        returns resource configurations matching the properties. For more information about query components, see the
        Query Components section in the Config Developer Guide. If you run an aggregation query (i.e., using GROUP BY or
        using aggregate functions such as COUNT; e.g., SELECT resourceId, COUNT(*) WHERE resourceType = 'AWS::IAM::Role'
        GROUP BY resourceId) and do not specify the MaxResults or the Limit query parameters, the default page size is
        set to 500. If you run a non-aggregation query (i.e., not using GROUP BY or aggregate function; e.g., SELECT *
        WHERE resourceType = 'AWS::IAM::Role') and do not specify the MaxResults or the Limit query parameters, the
        default page size is set to 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidExpressionException; InvalidLimitException; InvalidNextTokenException;
                NoSuchConfigurationAggregatorException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.select_aggregate_resource_config(
                x_amz_target, request_options=request_options
            ),
        )

    async def select_resource_config(
        self,
        x_amz_target: XAmzTargetSelectResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Accepts a structured query language (SQL) SELECT command, performs the corresponding search, and returns
        resource configurations matching the properties. For more information about query components, see the Query
        Components section in the Config Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidExpressionException; InvalidLimitException; InvalidNextTokenException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.select_resource_config(x_amz_target, request_options=request_options)
        )

    async def start_config_rules_evaluation(
        self,
        x_amz_target: XAmzTargetStartConfigRulesEvaluationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Runs an on-demand evaluation for the specified Config rules against the last known configuration state of the
        resources. Use StartConfigRulesEvaluation when you want to test that a rule you updated is working as expected.
        StartConfigRulesEvaluation does not re-record the latest configuration state for your resources. It re-runs an
        evaluation against the last known state of your resources. You can specify up to 25 Config rules per request. An
        existing StartConfigRulesEvaluation call for the specified rules must complete before you can call the API
        again. If you chose to have Config stream to an Amazon SNS topic, you will receive a ConfigRuleEvaluationStarted
        notification when the evaluation starts. You don't need to call the StartConfigRulesEvaluation API to run an
        evaluation for a new rule. When you create a rule, Config evaluates your resources against the rule
        automatically. The StartConfigRulesEvaluation API is useful if you want to run on-demand evaluations, such as
        the following example: You have a custom rule that evaluates your IAM resources every 24 hours. You update your
        Lambda function to add additional conditions to your rule. Instead of waiting for the next periodic eva

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidParameterValueException; LimitExceededException; NoSuchConfigRuleException;
                ResourceInUseException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_config_rules_evaluation(x_amz_target, request_options=request_options)
        )

    async def start_configuration_recorder(
        self,
        x_amz_target: XAmzTargetStartConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the customer managed configuration recorder. The customer managed configuration recorder will begin
        recording configuration changes for the resource types you specify. You must have created a delivery channel to
        successfully start the customer managed configuration recorder. You can use the PutDeliveryChannel operation to
        create a delivery channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoAvailableDeliveryChannelException; NoSuchConfigurationRecorderException;
                UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_configuration_recorder(x_amz_target, request_options=request_options)
        )

    async def start_remediation_execution(
        self,
        x_amz_target: XAmzTargetStartRemediationExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Runs an on-demand remediation for the specified Config rules against the last known remediation
        configuration. It runs an execution against the current state of your resources. Remediation execution is
        asynchronous. You can specify up to 100 resource keys per request. An existing StartRemediationExecution call
        for the specified resource keys must complete before you can call the API again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InsufficientPermissionsException; InvalidParameterValueException;
                NoSuchRemediationConfigurationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_remediation_execution(x_amz_target, request_options=request_options)
        )

    async def start_resource_evaluation(
        self,
        x_amz_target: XAmzTargetStartResourceEvaluationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Runs an on-demand evaluation for the specified resource to determine whether the resource details will comply
        with configured Config rules. You can also use it for evaluation purposes. Config recommends using an evaluation
        context. It runs an execution against the resource details with all of the Config rules in your account that
        match with the specified proactive mode and resource type. Ensure you have the cloudformation:DescribeType role
        setup to validate the resource type schema. You can find the Resource type schema in "Amazon Web Services public
        extensions" within the CloudFormation registry or with the following CLI commmand: aws cloudformation
        describe-type --type-name "AWS::S3::Bucket" --type RESOURCE. For more information, see Managing extensions
        through the CloudFormation registry and Amazon Web Services resource and property types reference in the
        CloudFormation User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: IdempotentParameterMismatch; InvalidParameterValueException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_resource_evaluation(x_amz_target, request_options=request_options)
        )

    async def stop_configuration_recorder(
        self,
        x_amz_target: XAmzTargetStopConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops the customer managed configuration recorder. The customer managed configuration recorder will stop
        recording configuration changes for the resource types you have specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchConfigurationRecorderException; UnmodifiableEntityException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_configuration_recorder(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates the specified tags to a resource with the specified ResourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed. If existing tags are specified, however, then
        their values will be updated. When a resource is deleted, the tags associated with that resource are deleted as
        well.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; TooManyTagsException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAwsConfigWithRawResponse:
        return self._with_raw_response


class AwsConfigWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_aggregate_resource_config(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetAggregateResourceConfigErrorBody]:
        """Returns the current configuration items for resources that are present in your Config aggregator. The
        operation also returns a list of resources that are not processed in the current request. If there are no
        unprocessed resources, the operation returns an empty unprocessedResourceIdentifiers list. The API does not
        return results for deleted resources. The API does not return tags and relationships.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetAggregateResourceConfig"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_aggregate_resource_config_error_mapper,
            request_options=request_options,
        )

    def batch_get_resource_config(
        self,
        x_amz_target: XAmzTargetBatchGetResourceConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetResourceConfigErrorBody]:
        """Returns the BaseConfigurationItem for one or more requested resources. The operation also returns a list of
        resources that are not processed in the current request. If there are no unprocessed resources, the operation
        returns an empty unprocessedResourceKeys list. The API does not return results for deleted resources. The API
        does not return any tags for the requested resources. This information is filtered out of the
        supplementaryConfiguration section of the API response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetResourceConfig"),
            headers=[
                param[XAmzTargetBatchGetResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_resource_config_error_mapper,
            request_options=request_options,
        )

    def delete_aggregation_authorization(
        self,
        x_amz_target: XAmzTargetDeleteAggregationAuthorizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAggregationAuthorizationErrorBody]:
        """Deletes the authorization granted to the specified configuration aggregator account in a specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAggregationAuthorization"),
            headers=[
                param[XAmzTargetDeleteAggregationAuthorizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_aggregation_authorization_error_mapper,
            request_options=request_options,
        )

    def delete_config_rule(
        self, x_amz_target: XAmzTargetDeleteConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteConfigRuleErrorBody]:
        """Deletes the specified Config rule and all of its evaluation results. Config sets the state of a rule to
        DELETING until the deletion is complete. You cannot update a rule while it is in this state. If you make a
        PutConfigRule or DeleteConfigRule request for the rule, you will receive a ResourceInUseException. You can check
        the state of a rule by using the DescribeConfigRules request. Recommendation: Consider excluding the
        AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will
        not be recorde

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConfigRule"),
            headers=[
                param[XAmzTargetDeleteConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_config_rule_error_mapper,
            request_options=request_options,
        )

    def delete_configuration_aggregator(
        self,
        x_amz_target: XAmzTargetDeleteConfigurationAggregatorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteConfigurationAggregatorErrorBody]:
        """Deletes the specified configuration aggregator and the aggregated data associated with the aggregator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConfigurationAggregator"),
            headers=[
                param[XAmzTargetDeleteConfigurationAggregatorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_configuration_aggregator_error_mapper,
            request_options=request_options,
        )

    def delete_configuration_recorder(
        self,
        x_amz_target: XAmzTargetDeleteConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteConfigurationRecorderErrorBody]:
        """Deletes the customer managed configuration recorder. This operation does not delete the configuration
        information that was previously recorded. You will be able to access the previously recorded information by
        using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config
        console until you have created a new customer managed configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConfigurationRecorder"),
            headers=[
                param[XAmzTargetDeleteConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    def delete_conformance_pack(
        self, x_amz_target: XAmzTargetDeleteConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteConformancePackErrorBody]:
        """Deletes the specified conformance pack and all the Config rules, remediation actions, and all evaluation
        results within that conformance pack. Config sets the conformance pack to DELETE_IN_PROGRESS until the deletion
        is complete. You cannot update a conformance pack while it is in this state. Recommendation: Consider excluding
        the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will
        not be recorded in the associated resource’s history.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConformancePack"),
            headers=[
                param[XAmzTargetDeleteConformancePackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_conformance_pack_error_mapper,
            request_options=request_options,
        )

    def delete_delivery_channel(
        self, x_amz_target: XAmzTargetDeleteDeliveryChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteDeliveryChannelErrorBody]:
        """Deletes the delivery channel. Before you can delete the delivery channel, you must stop the customer managed
        configuration recorder. You can use the StopConfigurationRecorder operation to stop the customer managed
        configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliveryChannel"),
            headers=[
                param[XAmzTargetDeleteDeliveryChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_delivery_channel_error_mapper,
            request_options=request_options,
        )

    def delete_evaluation_results(
        self,
        x_amz_target: XAmzTargetDeleteEvaluationResultsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEvaluationResultsErrorBody]:
        """Deletes the evaluation results for the specified Config rule. You can specify one Config rule per request.
        After you delete the evaluation results, you can call the StartConfigRulesEvaluation API to start evaluating
        your Amazon Web Services resources against the rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEvaluationResults"),
            headers=[
                param[XAmzTargetDeleteEvaluationResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_evaluation_results_error_mapper,
            request_options=request_options,
        )

    def delete_organization_config_rule(
        self,
        x_amz_target: XAmzTargetDeleteOrganizationConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteOrganizationConfigRuleErrorBody]:
        """Deletes the specified organization Config rule and all of its evaluation results from all member accounts in
        that organization. Only a management account and a delegated administrator account can delete an organization
        Config rule. When calling this API with a delegated administrator, you must ensure Organizations
        ListDelegatedAdministrator permissions are added. Config sets the state of a rule to DELETE_IN_PROGRESS until
        the deletion is complete. You cannot update a rule while it is in this state. Recommendation: Consider excluding
        the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteOrganizationConfigRule"),
            headers=[
                param[XAmzTargetDeleteOrganizationConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_organization_config_rule_error_mapper,
            request_options=request_options,
        )

    def delete_organization_conformance_pack(
        self,
        x_amz_target: XAmzTargetDeleteOrganizationConformancePackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteOrganizationConformancePackErrorBody]:
        """Deletes the specified organization conformance pack and all of the Config rules and remediation actions from
        all member accounts in that organization. Only a management account or a delegated administrator account can
        delete an organization conformance pack. When calling this API with a delegated administrator, you must ensure
        Organizations ListDelegatedAdministrator permissions are added. Config sets the state of a conformance pack to
        DELETE_IN_PROGRESS until the deletion is complete. You cannot update a conformance pack while it is in this
        state. Recommendation: Consider excluding the AWS::Config::ResourceCompliance resource type from recording
        before deleting rules Deleting rules creates configuration items (CIs) for AWS::Config::ResourceCompliance that
        can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of
        resource types, this can lead to a spike in the number of CIs recorded. To avoid the associated costs, you can
        opt to disable recording for the AWS::Config::ResourceCompliance resource type before deleting rules, and
        re-enable recording after the rules have been deleted. However, since deleting rules is an asynchronous

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteOrganizationConformancePack"),
            headers=[
                param[XAmzTargetDeleteOrganizationConformancePackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_organization_conformance_pack_error_mapper,
            request_options=request_options,
        )

    def delete_pending_aggregation_request(
        self,
        x_amz_target: XAmzTargetDeletePendingAggregationRequestOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePendingAggregationRequestErrorBody]:
        """Deletes pending authorization requests for a specified aggregator account in a specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePendingAggregationRequest"),
            headers=[
                param[XAmzTargetDeletePendingAggregationRequestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_pending_aggregation_request_error_mapper,
            request_options=request_options,
        )

    def delete_remediation_configuration(
        self,
        x_amz_target: XAmzTargetDeleteRemediationConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRemediationConfigurationErrorBody]:
        """Deletes the remediation configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRemediationConfiguration"),
            headers=[
                param[XAmzTargetDeleteRemediationConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_remediation_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetDeleteRemediationExceptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRemediationExceptionsErrorBody]:
        """Deletes one or more remediation exceptions mentioned in the resource keys. Config generates a remediation
        exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions
        blocks auto-remediation until the exception is cleared.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRemediationExceptions"),
            headers=[
                param[XAmzTargetDeleteRemediationExceptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_remediation_exceptions_error_mapper,
            request_options=request_options,
        )

    def delete_resource_config(
        self, x_amz_target: XAmzTargetDeleteResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteResourceConfigErrorBody]:
        """Records the configuration state for a custom resource that has been deleted. This API records a new
        ConfigurationItem with a ResourceDeleted status. You can retrieve the ConfigurationItems recorded for this
        resource in your Config History.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourceConfig"),
            headers=[
                param[XAmzTargetDeleteResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_resource_config_error_mapper,
            request_options=request_options,
        )

    def delete_retention_configuration(
        self,
        x_amz_target: XAmzTargetDeleteRetentionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRetentionConfigurationErrorBody]:
        """Deletes the retention configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRetentionConfiguration"),
            headers=[
                param[XAmzTargetDeleteRetentionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_retention_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_stored_query(
        self, x_amz_target: XAmzTargetDeleteStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteStoredQueryErrorBody]:
        """Deletes the stored query for a single Amazon Web Services account and a single Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteStoredQuery"),
            headers=[
                param[XAmzTargetDeleteStoredQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_stored_query_error_mapper,
            request_options=request_options,
        )

    def deliver_config_snapshot(
        self, x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeliverConfigSnapshotErrorBody]:
        """Schedules delivery of a configuration snapshot to the Amazon S3 bucket in the specified delivery channel.
        After the delivery has started, Config sends the following notifications using an Amazon SNS topic that you have
        specified. Notification of the start of the delivery. Notification of the completion of the delivery, if the
        delivery was successfully completed. Notification of delivery failure, if the delivery failed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeliverConfigSnapshot"),
            headers=[
                param[XAmzTargetDeliverConfigSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deliver_config_snapshot_error_mapper,
            request_options=request_options,
        )

    def describe_aggregate_compliance_by_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAggregateComplianceByConfigRulesErrorBody]:
        """Returns a list of compliant and noncompliant rules with the number of resources for compliant and
        noncompliant rules. Does not display rules that do not have compliance results. The results can return an empty
        result page, but if you have a nextToken, the results are displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAggregateComplianceByConfigRules"),
            headers=[
                param[XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_aggregate_compliance_by_config_rules_error_mapper,
            request_options=request_options,
        )

    def describe_aggregate_compliance_by_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAggregateComplianceByConformancePacksErrorBody]:
        """Returns a list of the existing and deleted conformance packs and their associated compliance status with the
        count of compliant and noncompliant Config rules within each conformance pack. Also returns the total rule count
        which includes compliant rules, noncompliant rules, and rules that cannot be evaluated due to insufficient data.
        The results can return an empty result page, but if you have a nextToken, the results are displayed on the next
        page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAggregateComplianceByConformancePacks"),
            headers=[
                param[XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_aggregate_compliance_by_conformance_packs_error_mapper,
            request_options=request_options,
        )

    def describe_aggregation_authorizations(
        self,
        x_amz_target: XAmzTargetDescribeAggregationAuthorizationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAggregationAuthorizationsErrorBody]:
        """Returns a list of authorizations granted to various aggregator accounts and regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAggregationAuthorizations"),
            headers=[
                param[XAmzTargetDescribeAggregationAuthorizationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_aggregation_authorizations_error_mapper,
            request_options=request_options,
        )

    def describe_compliance_by_config_rule(
        self,
        x_amz_target: XAmzTargetDescribeComplianceByConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeComplianceByConfigRuleErrorBody]:
        """Indicates whether the specified Config rules are compliant. If a rule is noncompliant, this operation returns
        the number of Amazon Web Services resources that do not comply with the rule. A rule is compliant if all of the
        evaluated resources comply with it. It is noncompliant if any of these resources do not comply. If Config has no
        current evaluation results for the rule, it returns INSUFFICIENT_DATA. This result might indicate one of the
        following conditions: Config has never invoked an evaluation for the rule. To check whether it has, use the
        DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime.
        The rule's Lambda function is failing to send evaluation results to Config. Verify that the role you assigned to
        your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom rule, verify
        that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda function has
        returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or removed from
        the rule's scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeComplianceByConfigRule"),
            headers=[
                param[XAmzTargetDescribeComplianceByConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_compliance_by_config_rule_error_mapper,
            request_options=request_options,
        )

    def describe_compliance_by_resource(
        self,
        x_amz_target: XAmzTargetDescribeComplianceByResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeComplianceByResourceErrorBody]:
        """Indicates whether the specified Amazon Web Services resources are compliant. If a resource is noncompliant,
        this operation returns the number of Config rules that the resource does not comply with. A resource is
        compliant if it complies with all the Config rules that evaluate it. It is noncompliant if it does not comply
        with one or more of these rules. If Config has no current evaluation results for the resource, it returns
        INSUFFICIENT_DATA. This result might indicate one of the following conditions about the rules that evaluate the
        resource: Config has never invoked an evaluation for the rule. To check whether it has, use the
        DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime.
        The rule's Lambda function is failing to send evaluation results to Config. Verify that the role that you
        assigned to your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom
        rule, verify that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda
        function has returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or
        removed from

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeComplianceByResource"),
            headers=[
                param[XAmzTargetDescribeComplianceByResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_compliance_by_resource_error_mapper,
            request_options=request_options,
        )

    def describe_config_rule_evaluation_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigRuleEvaluationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigRuleEvaluationStatusErrorBody]:
        """Returns status information for each of your Config managed rules. The status includes information such as the
        last time Config invoked the rule, the last time Config failed to invoke the rule, and the related error for the
        last failure.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigRuleEvaluationStatus"),
            headers=[
                param[XAmzTargetDescribeConfigRuleEvaluationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_config_rule_evaluation_status_error_mapper,
            request_options=request_options,
        )

    def describe_config_rules(
        self, x_amz_target: XAmzTargetDescribeConfigRulesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeConfigRulesErrorBody]:
        """Returns details about your Config rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigRules"),
            headers=[
                param[XAmzTargetDescribeConfigRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_config_rules_error_mapper,
            request_options=request_options,
        )

    def describe_configuration_aggregator_sources_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationAggregatorSourcesStatusErrorBody]:
        """Returns status information for sources within an aggregator. The status includes information about the last
        time Config verified authorization between the source account and an aggregator account. In case of a failure,
        the status contains the related error code or message.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationAggregatorSourcesStatus"),
            headers=[
                param[XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_configuration_aggregator_sources_status_error_mapper,
            request_options=request_options,
        )

    def describe_configuration_aggregators(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationAggregatorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationAggregatorsErrorBody]:
        """Returns the details of one or more configuration aggregators. If the configuration aggregator is not
        specified, this operation returns the details for all the configuration aggregators associated with the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationAggregators"),
            headers=[
                param[XAmzTargetDescribeConfigurationAggregatorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_configuration_aggregators_error_mapper,
            request_options=request_options,
        )

    def describe_configuration_recorder_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationRecorderStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationRecorderStatusErrorBody]:
        """Returns the current status of the configuration recorder you specify as well as the status of the last
        recording event for the configuration recorders. For a detailed status of recording events over time, add your
        Config events to Amazon CloudWatch metrics and use CloudWatch metrics. If a configuration recorder is not
        specified, this operation returns the status for the customer managed configuration recorder configured for the
        account, if applicable. When making a request to this operation, you can only specify one configuration
        recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationRecorderStatus"),
            headers=[
                param[XAmzTargetDescribeConfigurationRecorderStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_configuration_recorder_status_error_mapper,
            request_options=request_options,
        )

    def describe_configuration_recorders(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationRecordersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationRecordersErrorBody]:
        """Returns details for the configuration recorder you specify. If a configuration recorder is not specified,
        this operation returns details for the customer managed configuration recorder configured for the account, if
        applicable. When making a request to this operation, you can only specify one configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationRecorders"),
            headers=[
                param[XAmzTargetDescribeConfigurationRecordersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_configuration_recorders_error_mapper,
            request_options=request_options,
        )

    def describe_conformance_pack_compliance(
        self,
        x_amz_target: XAmzTargetDescribeConformancePackComplianceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConformancePackComplianceErrorBody]:
        """Returns compliance details for each rule in that conformance pack. You must provide exact rule names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConformancePackCompliance"),
            headers=[
                param[XAmzTargetDescribeConformancePackComplianceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_conformance_pack_compliance_error_mapper,
            request_options=request_options,
        )

    def describe_conformance_pack_status(
        self,
        x_amz_target: XAmzTargetDescribeConformancePackStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConformancePackStatusErrorBody]:
        """Provides one or more conformance packs deployment status. If there are no conformance packs then you will see
        an empty result.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConformancePackStatus"),
            headers=[
                param[XAmzTargetDescribeConformancePackStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_conformance_pack_status_error_mapper,
            request_options=request_options,
        )

    def describe_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeConformancePacksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConformancePacksErrorBody]:
        """Returns a list of one or more conformance packs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConformancePacks"),
            headers=[
                param[XAmzTargetDescribeConformancePacksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_conformance_packs_error_mapper,
            request_options=request_options,
        )

    def describe_delivery_channel_status(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryChannelStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliveryChannelStatusErrorBody]:
        """Returns the current status of the specified delivery channel. If a delivery channel is not specified, this
        operation returns the current status of all delivery channels associated with the account. Currently, you can
        specify only one delivery channel per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveryChannelStatus"),
            headers=[
                param[XAmzTargetDescribeDeliveryChannelStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_delivery_channel_status_error_mapper,
            request_options=request_options,
        )

    def describe_delivery_channels(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryChannelsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliveryChannelsErrorBody]:
        """Returns details about the specified delivery channel. If a delivery channel is not specified, this operation
        returns the details of all delivery channels associated with the account. Currently, you can specify only one
        delivery channel per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveryChannels"),
            headers=[
                param[XAmzTargetDescribeDeliveryChannelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_delivery_channels_error_mapper,
            request_options=request_options,
        )

    def describe_organization_config_rule_statuses(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationConfigRuleStatusesErrorBody]:
        """Provides organization Config rule deployment status for an organization. The status is not considered
        successful until organization Config rule is successfully deployed in all the member accounts with an exception
        of excluded accounts. When you specify the limit and the next token, you receive a paginated response. Limit and
        next token are not applicable if you specify organization Config rule names. It is only applicable, when you
        request all the organization Config rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrganizationConfigRuleStatuses"),
            headers=[
                param[XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_organization_config_rule_statuses_error_mapper,
            request_options=request_options,
        )

    def describe_organization_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConfigRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationConfigRulesErrorBody]:
        """Returns a list of organization Config rules. When you specify the limit and the next token, you receive a
        paginated response. Limit and next token are not applicable if you specify organization Config rule names. It is
        only applicable, when you request all the organization Config rules. For accounts within an organization If you
        deploy an organizational rule or conformance pack in an organization administrator account, and then establish a
        delegated administrator and deploy an organizational rule or conformance pack in the delegated administrator
        account, you won't be able to see the organizational rule or conformance pack in the organization administrator
        account from the delegated administrator account or see the organizational rule or conformance pack in the
        delegated administrator account from organization administrator account. The DescribeOrganizationConfigRules and
        DescribeOrganizationConformancePacks APIs can only see and interact with the organization-related resource that
        were deployed from within the account calling those APIs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrganizationConfigRules"),
            headers=[
                param[XAmzTargetDescribeOrganizationConfigRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_organization_config_rules_error_mapper,
            request_options=request_options,
        )

    def describe_organization_conformance_pack_statuses(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConformancePackStatusesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationConformancePackStatusesErrorBody]:
        """Provides organization conformance pack deployment status for an organization. The status is not considered
        successful until organization conformance pack is successfully deployed in all the member accounts with an
        exception of excluded accounts. When you specify the limit and the next token, you receive a paginated response.
        Limit and next token are not applicable if you specify organization conformance pack names. They are only
        applicable, when you request all the organization conformance packs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrganizationConformancePackStatuses"),
            headers=[
                param[XAmzTargetDescribeOrganizationConformancePackStatusesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_organization_conformance_pack_statuses_error_mapper,
            request_options=request_options,
        )

    def describe_organization_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConformancePacksOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationConformancePacksErrorBody]:
        """Returns a list of organization conformance packs. When you specify the limit and the next token, you receive
        a paginated response. Limit and next token are not applicable if you specify organization conformance packs
        names. They are only applicable, when you request all the organization conformance packs. For accounts within an
        organization If you deploy an organizational rule or conformance pack in an organization administrator account,
        and then establish a delegated administrator and deploy an organizational rule or conformance pack in the
        delegated administrator account, you won't be able to see the organizational rule or conformance pack in the
        organization administrator account from the delegated administrator account or see the organizational rule or
        conformance pack in the delegated administrator account from organization administrator account. The
        DescribeOrganizationConfigRules and DescribeOrganizationConformancePacks APIs can only see and interact with the
        organization-related resource that were deployed from within the account calling those APIs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrganizationConformancePacks"),
            headers=[
                param[XAmzTargetDescribeOrganizationConformancePacksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_organization_conformance_packs_error_mapper,
            request_options=request_options,
        )

    def describe_pending_aggregation_requests(
        self,
        x_amz_target: XAmzTargetDescribePendingAggregationRequestsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePendingAggregationRequestsErrorBody]:
        """Returns a list of all pending aggregation requests.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePendingAggregationRequests"),
            headers=[
                param[XAmzTargetDescribePendingAggregationRequestsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_pending_aggregation_requests_error_mapper,
            request_options=request_options,
        )

    def describe_remediation_configurations(
        self,
        x_amz_target: XAmzTargetDescribeRemediationConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the details of one or more remediation configurations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRemediationConfigurations"),
            headers=[
                param[XAmzTargetDescribeRemediationConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetDescribeRemediationExceptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRemediationExceptionsErrorBody]:
        """Returns the details of one or more remediation exceptions. A detailed view of a remediation exception for a
        set of resources that includes an explanation of an exception and the time when the exception will be deleted.
        When you specify the limit and the next token, you receive a paginated response. Config generates a remediation
        exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions
        blocks auto-remediation until the exception is cleared. When you specify the limit and the next token, you
        receive a paginated response. Limit and next token are not applicable if you request resources in batch. It is
        only applicable, when you request all resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRemediationExceptions"),
            headers=[
                param[XAmzTargetDescribeRemediationExceptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_remediation_exceptions_error_mapper,
            request_options=request_options,
        )

    def describe_remediation_execution_status(
        self,
        x_amz_target: XAmzTargetDescribeRemediationExecutionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRemediationExecutionStatusErrorBody]:
        """Provides a detailed view of a Remediation Execution for a set of resources including state, timestamps for
        when steps for the remediation execution occur, and any error messages for steps that have failed. When you
        specify the limit and the next token, you receive a paginated response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRemediationExecutionStatus"),
            headers=[
                param[XAmzTargetDescribeRemediationExecutionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_remediation_execution_status_error_mapper,
            request_options=request_options,
        )

    def describe_retention_configurations(
        self,
        x_amz_target: XAmzTargetDescribeRetentionConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRetentionConfigurationsErrorBody]:
        """Returns the details of one or more retention configurations. If the retention configuration name is not
        specified, this operation returns the details for all the retention configurations for that account. Currently,
        Config supports only one retention configuration per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRetentionConfigurations"),
            headers=[
                param[XAmzTargetDescribeRetentionConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_retention_configurations_error_mapper,
            request_options=request_options,
        )

    def get_aggregate_compliance_details_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateComplianceDetailsByConfigRuleErrorBody]:
        """Returns the evaluation results for the specified Config rule for a specific resource in a rule. The results
        indicate which Amazon Web Services resources were evaluated by the rule, when each resource was last evaluated,
        and whether each resource complies with the rule. The results can return an empty result page. But if you have a
        nextToken, the results are displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateComplianceDetailsByConfigRule"),
            headers=[
                param[XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_aggregate_compliance_details_by_config_rule_error_mapper,
            request_options=request_options,
        )

    def get_aggregate_config_rule_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateConfigRuleComplianceSummaryErrorBody]:
        """Returns the number of compliant and noncompliant rules for one or more accounts and regions in an aggregator.
        The results can return an empty result page, but if you have a nextToken, the results are displayed on the next
        page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateConfigRuleComplianceSummary"),
            headers=[
                param[XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_aggregate_config_rule_compliance_summary_error_mapper,
            request_options=request_options,
        )

    def get_aggregate_conformance_pack_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateConformancePackComplianceSummaryErrorBody]:
        """Returns the count of compliant and noncompliant conformance packs across all Amazon Web Services accounts and
        Amazon Web Services Regions in an aggregator. You can filter based on Amazon Web Services account ID or Amazon
        Web Services Region. The results can return an empty result page, but if you have a nextToken, the results are
        displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateConformancePackComplianceSummary"),
            headers=[
                param[XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_aggregate_conformance_pack_compliance_summary_error_mapper,
            request_options=request_options,
        )

    def get_aggregate_discovered_resource_counts(
        self,
        x_amz_target: XAmzTargetGetAggregateDiscoveredResourceCountsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateDiscoveredResourceCountsErrorBody]:
        """Returns the resource counts across accounts and regions that are present in your Config aggregator. You can
        request the resource counts by providing filters and GroupByKey. For example, if the input contains accountID
        12345678910 and region us-east-1 in filters, the API returns the count of resources in account ID 12345678910
        and region us-east-1. If the input contains ACCOUNT_ID as a GroupByKey, the API returns resource counts for all
        source accounts that are present in your aggregator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateDiscoveredResourceCounts"),
            headers=[
                param[XAmzTargetGetAggregateDiscoveredResourceCountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_aggregate_discovered_resource_counts_error_mapper,
            request_options=request_options,
        )

    def get_aggregate_resource_config(
        self,
        x_amz_target: XAmzTargetGetAggregateResourceConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateResourceConfigErrorBody]:
        """Returns configuration item that is aggregated for your specific resource in a specific source account and
        region. The API does not return results for deleted resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateResourceConfig"),
            headers=[
                param[XAmzTargetGetAggregateResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_aggregate_resource_config_error_mapper,
            request_options=request_options,
        )

    def get_compliance_details_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetComplianceDetailsByConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComplianceDetailsByConfigRuleErrorBody]:
        """Returns the evaluation results for the specified Config rule. The results indicate which Amazon Web Services
        resources were evaluated by the rule, when each resource was last evaluated, and whether each resource complies
        with the rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceDetailsByConfigRule"),
            headers=[
                param[XAmzTargetGetComplianceDetailsByConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_compliance_details_by_config_rule_error_mapper,
            request_options=request_options,
        )

    def get_compliance_details_by_resource(
        self,
        x_amz_target: XAmzTargetGetComplianceDetailsByResourceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComplianceDetailsByResourceErrorBody]:
        """Returns the evaluation results for the specified Amazon Web Services resource. The results indicate which
        Config rules were used to evaluate the resource, when each rule was last invoked, and whether the resource
        complies with each rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceDetailsByResource"),
            headers=[
                param[XAmzTargetGetComplianceDetailsByResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_compliance_details_by_resource_error_mapper,
            request_options=request_options,
        )

    def get_compliance_summary_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetComplianceSummaryByConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the number of Config rules that are compliant and noncompliant, up to a maximum of 25 for each.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceSummaryByConfigRule"),
            headers=[
                param[XAmzTargetGetComplianceSummaryByConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_compliance_summary_by_resource_type(
        self,
        x_amz_target: XAmzTargetGetComplianceSummaryByResourceTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComplianceSummaryByResourceTypeErrorBody]:
        """Returns the number of resources that are compliant and the number that are noncompliant. You can specify one
        or more resource types to get these numbers for each resource type. The maximum number returned is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceSummaryByResourceType"),
            headers=[
                param[XAmzTargetGetComplianceSummaryByResourceTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_compliance_summary_by_resource_type_error_mapper,
            request_options=request_options,
        )

    def get_conformance_pack_compliance_details(
        self,
        x_amz_target: XAmzTargetGetConformancePackComplianceDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetConformancePackComplianceDetailsErrorBody]:
        """Returns compliance details of a conformance pack for all Amazon Web Services resources that are monitered by
        conformance pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetConformancePackComplianceDetails"),
            headers=[
                param[XAmzTargetGetConformancePackComplianceDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_conformance_pack_compliance_details_error_mapper,
            request_options=request_options,
        )

    def get_conformance_pack_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetConformancePackComplianceSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetConformancePackComplianceSummaryErrorBody]:
        """Returns compliance details for the conformance pack based on the cumulative compliance results of all the
        rules in that conformance pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetConformancePackComplianceSummary"),
            headers=[
                param[XAmzTargetGetConformancePackComplianceSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_conformance_pack_compliance_summary_error_mapper,
            request_options=request_options,
        )

    def get_custom_rule_policy(
        self, x_amz_target: XAmzTargetGetCustomRulePolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCustomRulePolicyErrorBody]:
        """Returns the policy definition containing the logic for your Config Custom Policy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCustomRulePolicy"),
            headers=[
                param[XAmzTargetGetCustomRulePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_custom_rule_policy_error_mapper,
            request_options=request_options,
        )

    def get_discovered_resource_counts(
        self,
        x_amz_target: XAmzTargetGetDiscoveredResourceCountsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDiscoveredResourceCountsErrorBody]:
        """Returns the resource types, the number of each resource type, and the total number of resources that Config
        is recording in this region for your Amazon Web Services account. Example Config is recording three resource
        types in the US East (Ohio) Region for your account: 25 EC2 instances, 20 IAM users, and 15 S3 buckets. You make
        a call to the GetDiscoveredResourceCounts action and specify that you want all resource types. Config returns
        the following: The resource types (EC2 instances, IAM users, and S3 buckets). The number of each resource type
        (25, 20, and 15). The total number of all resources (60). The response is paginated. By default, Config lists
        100 ResourceCount objects on each page. You can customize this number with the limit parameter. The response
        includes a nextToken string. To get the next page of results, run the request again and specify the string for
        the nextToken parameter. If you make a call to the GetDiscoveredResourceCounts action, you might not immediately
        receive resource counts in the following situations: You are a new Config customer. You just enabled resource
        recording. It might take a few minutes for Config to record and count your resources. Wait a few

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDiscoveredResourceCounts"),
            headers=[
                param[XAmzTargetGetDiscoveredResourceCountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_discovered_resource_counts_error_mapper,
            request_options=request_options,
        )

    def get_organization_config_rule_detailed_status(
        self,
        x_amz_target: XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOrganizationConfigRuleDetailedStatusErrorBody]:
        """Returns detailed status for each member account within an organization for a given organization Config rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOrganizationConfigRuleDetailedStatus"),
            headers=[
                param[XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_organization_config_rule_detailed_status_error_mapper,
            request_options=request_options,
        )

    def get_organization_conformance_pack_detailed_status(
        self,
        x_amz_target: XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOrganizationConformancePackDetailedStatusErrorBody]:
        """Returns detailed status for each member account within an organization for a given organization conformance
        pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOrganizationConformancePackDetailedStatus"),
            headers=[
                param[XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_organization_conformance_pack_detailed_status_error_mapper,
            request_options=request_options,
        )

    def get_organization_custom_rule_policy(
        self,
        x_amz_target: XAmzTargetGetOrganizationCustomRulePolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOrganizationCustomRulePolicyErrorBody]:
        """Returns the policy definition containing the logic for your organization Config Custom Policy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOrganizationCustomRulePolicy"),
            headers=[
                param[XAmzTargetGetOrganizationCustomRulePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_organization_custom_rule_policy_error_mapper,
            request_options=request_options,
        )

    def get_resource_config_history(
        self,
        x_amz_target: XAmzTargetGetResourceConfigHistoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourceConfigHistoryErrorBody]:
        """For accurate reporting on the compliance status, you must record the AWS::Config::ResourceCompliance resource
        type. For more information, see Recording Amazon Web Services Resources in the Config Resources Developer Guide.
        Returns a list of configurations items (CIs) for the specified resource. Contents The list contains details
        about each state of the resource during the specified time interval. If you specified a retention period to
        retain your CIs between a minimum of 30 days and a maximum of 7 years (2557 days), Config returns the CIs for
        the specified retention period. Pagination The response is paginated. By default, Config returns a limit of 10
        configuration items per page. You can customize this number with the limit parameter. The response includes a
        nextToken string. To get the next page of results, run the request again and specify the string for the
        nextToken parameter. Each call to the API is limited to span a duration of seven days. It is likely that the
        number of records returned is smaller than the specified limit. In such cases, you can make another call, using
        the nextToken.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourceConfigHistory"),
            headers=[
                param[XAmzTargetGetResourceConfigHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_config_history_error_mapper,
            request_options=request_options,
        )

    def get_resource_evaluation_summary(
        self,
        x_amz_target: XAmzTargetGetResourceEvaluationSummaryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourceEvaluationSummaryErrorBody]:
        """Returns a summary of resource evaluation for the specified resource evaluation ID from the proactive rules
        that were run. The results indicate which evaluation context was used to evaluate the rules, which resource
        details were evaluated, the evaluation mode that was run, and whether the resource details comply with the
        configuration of the proactive rules. To see additional information about the evaluation result, such as which
        rule flagged a resource as NON_COMPLIANT, use the GetComplianceDetailsByResource API. For more information, see
        the Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourceEvaluationSummary"),
            headers=[
                param[XAmzTargetGetResourceEvaluationSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_resource_evaluation_summary_error_mapper,
            request_options=request_options,
        )

    def get_stored_query(
        self, x_amz_target: XAmzTargetGetStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStoredQueryErrorBody]:
        """Returns the details of a specific stored query.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStoredQuery"),
            headers=[
                param[XAmzTargetGetStoredQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_stored_query_error_mapper,
            request_options=request_options,
        )

    def list_aggregate_discovered_resources(
        self,
        x_amz_target: XAmzTargetListAggregateDiscoveredResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAggregateDiscoveredResourcesErrorBody]:
        """Accepts a resource type and returns a list of resource identifiers that are aggregated for a specific
        resource type across accounts and regions. A resource identifier includes the resource type, ID, (if available)
        the custom resource name, source account, and source region. You can narrow the results to include only
        resources that have specific resource IDs, or a resource name, or source account ID, or source region. For
        example, if the input consists of accountID 12345678910 and the region is us-east-1 for resource type
        AWS::EC2::Instance then the API returns all the EC2 instance identifiers of accountID 12345678910 and region
        us-east-1.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAggregateDiscoveredResources"),
            headers=[
                param[XAmzTargetListAggregateDiscoveredResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_aggregate_discovered_resources_error_mapper,
            request_options=request_options,
        )

    def list_conformance_pack_compliance_scores(
        self,
        x_amz_target: XAmzTargetListConformancePackComplianceScoresOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListConformancePackComplianceScoresErrorBody]:
        """Returns a list of conformance pack compliance scores. A compliance score is the percentage of the number of
        compliant rule-resource combinations in a conformance pack compared to the number of total possible
        rule-resource combinations in the conformance pack. This metric provides you with a high-level view of the
        compliance state of your conformance packs. You can use it to identify, investigate, and understand the level of
        compliance in your conformance packs. Conformance packs with no evaluation results will have a compliance score
        of INSUFFICIENT_DATA.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListConformancePackComplianceScores"),
            headers=[
                param[XAmzTargetListConformancePackComplianceScoresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_conformance_pack_compliance_scores_error_mapper,
            request_options=request_options,
        )

    def list_discovered_resources(
        self,
        x_amz_target: XAmzTargetListDiscoveredResourcesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDiscoveredResourcesErrorBody]:
        """Returns a list of resource resource identifiers for the specified resource types for the resources of that
        type. A resource identifier includes the resource type, ID, and (if available) the custom resource name. The
        results consist of resources that Config has discovered, including those that Config is not currently recording.
        You can narrow the results to include only resources that have specific resource IDs or a resource name. You can
        specify either resource IDs or a resource name, but not both, in the same request. CloudFormation stack
        recording behavior in Config When a CloudFormation stack fails to create (for example, it enters the
        ROLLBACK_FAILED state), Config does not record a configuration item (CI) for that stack. Configuration items are
        only recorded for stacks that reach the following states: CREATE_COMPLETE UPDATE_COMPLETE
        UPDATE_ROLLBACK_COMPLETE UPDATE_ROLLBACK_FAILED DELETE_FAILED DELETE_COMPLETE Because no CI is created for a
        failed stack creation, you won't see configuration history for that stack in Config, even after the stack is
        deleted. This helps make sure that Config only tracks resources that were successfully provisioned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDiscoveredResources"),
            headers=[
                param[XAmzTargetListDiscoveredResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_discovered_resources_error_mapper,
            request_options=request_options,
        )

    def list_resource_evaluations(
        self,
        x_amz_target: XAmzTargetListResourceEvaluationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceEvaluationsErrorBody]:
        """Returns a list of proactive resource evaluations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListResourceEvaluations"),
            headers=[
                param[XAmzTargetListResourceEvaluationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_resource_evaluations_error_mapper,
            request_options=request_options,
        )

    def list_stored_queries(
        self, x_amz_target: XAmzTargetListStoredQueriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListStoredQueriesErrorBody]:
        """Lists the stored queries for a single Amazon Web Services account and a single Amazon Web Services Region.
        The default is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListStoredQueries"),
            headers=[
                param[XAmzTargetListStoredQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_stored_queries_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """List the tags for Config resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def put_aggregation_authorization(
        self,
        x_amz_target: XAmzTargetPutAggregationAuthorizationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutAggregationAuthorizationErrorBody]:
        """Authorizes the aggregator account and region to collect data from the source account and region. Tags are
        added at creation and cannot be updated with this operation PutAggregationAuthorization is an idempotent API.
        Subsequent requests won’t create a duplicate resource if one was already created. If a following request has
        different tags values, Config will ignore these differences and treat it as an idempotent request of the
        previous. In this case, tags will not be updated, even if they are different. Use TagResource and UntagResource
        to update tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAggregationAuthorization"),
            headers=[
                param[XAmzTargetPutAggregationAuthorizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_aggregation_authorization_error_mapper,
            request_options=request_options,
        )

    def put_config_rule(
        self, x_amz_target: XAmzTargetPutConfigRuleOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutConfigRuleErrorBody]:
        """Adds or updates an Config rule to evaluate if your Amazon Web Services resources comply with your desired
        configurations. For information on how many Config rules you can have per account, see Service Limits in the
        Config Developer Guide. There are two types of rules: Config Managed Rules and Config Custom Rules. You can use
        PutConfigRule to create both Config Managed Rules and Config Custom Rules. Config Managed Rules are predefined,
        customizable rules created by Config. For a list of managed rules, see List of Config Managed Rules. If you are
        adding an Config managed rule, you must specify the rule's identifier for the SourceIdentifier key. Config
        Custom Rules are rules that you create from scratch. There are two ways to create Config custom rules: with
        Lambda functions ( Lambda Developer Guide) and with Guard (Guard GitHub Repository), a policy-as-code language.
        Config custom rules created with Lambda are called Config Custom Lambda Rules and Config custom rules created
        with Guard are called Config Custom Policy Rules. If you are adding a new Config Custom Lambda rule, you first
        need to create an Lambda function that the rule invokes to evaluate your resources. When you use PutC

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConfigRule"),
            headers=[
                param[XAmzTargetPutConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_config_rule_error_mapper,
            request_options=request_options,
        )

    def put_configuration_aggregator(
        self,
        x_amz_target: XAmzTargetPutConfigurationAggregatorOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutConfigurationAggregatorErrorBody]:
        """Creates and updates the configuration aggregator with the selected source accounts and regions. The source
        account can be individual account(s) or an organization. accountIds that are passed will be replaced with
        existing accounts. If you want to add additional accounts into the aggregator, call
        DescribeConfigurationAggregators to get the previous accounts and then append new ones. Config should be enabled
        in source accounts and regions you want to aggregate. If your source type is an organization, you must be signed
        in to the management account or a registered delegated administrator and all the features must be enabled in
        your organization. If the caller is a management account, Config calls EnableAwsServiceAccess API to enable
        integration between Config and Organizations. If the caller is a registered delegated administrator, Config
        calls ListDelegatedAdministrators API to verify whether the caller is a valid delegated administrator. To
        register a delegated administrator, see Register a Delegated Administrator in the Config developer guide. Tags
        are added at creation and cannot be updated with this operation PutConfigurationAggregator is an idempotent API.
        Subsequent requests wo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConfigurationAggregator"),
            headers=[
                param[XAmzTargetPutConfigurationAggregatorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_configuration_aggregator_error_mapper,
            request_options=request_options,
        )

    def put_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutConfigurationRecorderErrorBody]:
        """Creates or updates the customer managed configuration recorder. You can use this operation to create a new
        customer managed configuration recorder or to update the roleARN and the recordingGroup for an existing customer
        managed configuration recorder. To start the customer managed configuration recorder and begin recording
        configuration changes for the resource types you specify, use the StartConfigurationRecorder operation. For more
        information, see Working with the Configuration Recorder in the Config Developer Guide. One customer managed
        configuration recorder per account per Region You can create only one customer managed configuration recorder
        for each account for each Amazon Web Services Region. Default is to record all supported resource types,
        excluding the global IAM resource types If you have not specified values for the recordingGroup field, the
        default for the customer managed configuration recorder is to record all supported resource types, excluding the
        global IAM resource types: AWS::IAM::Group, AWS::IAM::Policy, AWS::IAM::Role, and AWS::IAM::User. Tags are added
        at creation and cannot be updated PutConfigurationRecorder is an idempotent API. Subsequent requests won’

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConfigurationRecorder"),
            headers=[
                param[XAmzTargetPutConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    def put_conformance_pack(
        self, x_amz_target: XAmzTargetPutConformancePackOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutConformancePackErrorBody]:
        """Creates or updates a conformance pack. A conformance pack is a collection of Config rules that can be easily
        deployed in an account and a region and across an organization. For information on how many conformance packs
        you can have per account, see Service Limits in the Config Developer Guide. When you use PutConformancePack to
        deploy conformance packs in your account, the operation can create Config rules and remediation actions without
        requiring config:PutConfigRule or config:PutRemediationConfigurations permissions in your account IAM policies.
        This API uses the AWSServiceRoleForConfigConforms service-linked role in your account to create conformance pack
        resources. This service-linked role includes the permissions to create Config rules and remediation
        configurations, even if your account IAM policies explicitly deny these actions. This API creates a
        service-linked role AWSServiceRoleForConfigConforms in your account. The service-linked role is created only
        when the role does not exist in your account. You must specify only one of the follow parameters: TemplateS3Uri,
        TemplateBody or TemplateSSMDocumentDetails. Tags are added at creation and cannot be updated with this operatio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConformancePack"),
            headers=[
                param[XAmzTargetPutConformancePackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_conformance_pack_error_mapper,
            request_options=request_options,
        )

    def put_delivery_channel(
        self, x_amz_target: XAmzTargetPutDeliveryChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutDeliveryChannelErrorBody]:
        """Creates or updates a delivery channel to deliver configuration information and other compliance information.
        You can use this operation to create a new delivery channel or to update the Amazon S3 bucket and the Amazon SNS
        topic of an existing delivery channel. For more information, see Working with the Delivery Channel in the Config
        Developer Guide. One delivery channel per account per Region You can have only one delivery channel for each
        account for each Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDeliveryChannel"),
            headers=[
                param[XAmzTargetPutDeliveryChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_delivery_channel_error_mapper,
            request_options=request_options,
        )

    def put_evaluations(
        self, x_amz_target: XAmzTargetPutEvaluationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutEvaluationsErrorBody]:
        """Used by an Lambda function to deliver evaluation results to Config. This operation is required in every
        Lambda function that is invoked by an Config rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEvaluations"),
            headers=[
                param[XAmzTargetPutEvaluationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_evaluations_error_mapper,
            request_options=request_options,
        )

    def put_external_evaluation(
        self, x_amz_target: XAmzTargetPutExternalEvaluationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutExternalEvaluationErrorBody]:
        """Add or updates the evaluations for process checks. This API checks if the rule is a process check when the
        name of the Config rule is provided.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutExternalEvaluation"),
            headers=[
                param[XAmzTargetPutExternalEvaluationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_external_evaluation_error_mapper,
            request_options=request_options,
        )

    def put_organization_config_rule(
        self,
        x_amz_target: XAmzTargetPutOrganizationConfigRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutOrganizationConfigRuleErrorBody]:
        """Adds or updates an Config rule for your entire organization to evaluate if your Amazon Web Services resources
        comply with your desired configurations. For information on how many organization Config rules you can have per
        account, see Service Limits in the Config Developer Guide. Only a management account and a delegated
        administrator can create or update an organization Config rule. When calling this API with a delegated
        administrator, you must ensure Organizations ListDelegatedAdministrator permissions are added. An organization
        can have up to 3 delegated administrators. This API enables organization service access through the
        EnableAWSServiceAccess action and creates a service-linked role AWSServiceRoleForConfigMultiAccountSetup in the
        management or delegated administrator account of your organization. The service-linked role is created only when
        the role does not exist in the caller account. Config verifies the existence of role with GetRole action. To use
        this API with delegated administrator, register a delegated administrator by calling Amazon Web Services
        Organization register-delegated-administrator for config-multiaccountsetup.amazonaws.com. There are two types of
        rules:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutOrganizationConfigRule"),
            headers=[
                param[XAmzTargetPutOrganizationConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_organization_config_rule_error_mapper,
            request_options=request_options,
        )

    def put_organization_conformance_pack(
        self,
        x_amz_target: XAmzTargetPutOrganizationConformancePackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutOrganizationConformancePackErrorBody]:
        """Deploys conformance packs across member accounts in an Amazon Web Services Organization. For information on
        how many organization conformance packs and how many Config rules you can have per account, see Service Limits
        in the Config Developer Guide. Only a management account and a delegated administrator can call this API. When
        calling this API with a delegated administrator, you must ensure Organizations ListDelegatedAdministrator
        permissions are added. An organization can have up to 3 delegated administrators. When you use
        PutOrganizationConformancePack to deploy conformance packs across member accounts, the operation can create
        Config rules and remediation actions without requiring config:PutConfigRule or
        config:PutRemediationConfigurations permissions in member account IAM policies. This API uses the
        AWSServiceRoleForConfigConforms service-linked role in each member account to create conformance pack resources.
        This service-linked role includes the permissions to create Config rules and remediation configurations, even if
        member account IAM policies explicitly deny these actions. This API enables organization service access for
        config-multiaccountsetup.amazonaws.com through the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutOrganizationConformancePack"),
            headers=[
                param[XAmzTargetPutOrganizationConformancePackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_organization_conformance_pack_error_mapper,
            request_options=request_options,
        )

    def put_remediation_configurations(
        self,
        x_amz_target: XAmzTargetPutRemediationConfigurationsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRemediationConfigurationsErrorBody]:
        """Adds or updates the remediation configuration with a specific Config rule with the selected target or action.
        The API creates the RemediationConfiguration object for the Config rule. The Config rule must already exist for
        you to add a remediation configuration. The target (SSM document) must exist and have permissions to use the
        target. Be aware of backward incompatible changes If you make backward incompatible changes to the SSM document,
        you must call this again to ensure the remediations can run. This API does not support adding remediation
        configurations for service-linked Config Rules such as Organization Config rules, the rules deployed by
        conformance packs, and rules deployed by Amazon Web Services Security Hub. Required fields For manual
        remediation configuration, you need to provide a value for automationAssumeRole or use a value in the
        assumeRolefield to remediate your resources. The SSM automation document can use either as long as it maps to a
        valid parameter. However, for automatic remediation configuration, the only valid assumeRole field value is
        AutomationAssumeRole and you need to provide a value for AutomationAssumeRole to remediate your resources. Auto
        remediatio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRemediationConfigurations"),
            headers=[
                param[XAmzTargetPutRemediationConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_remediation_configurations_error_mapper,
            request_options=request_options,
        )

    def put_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetPutRemediationExceptionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRemediationExceptionsErrorBody]:
        """A remediation exception is when a specified resource is no longer considered for auto-remediation. This API
        adds a new exception or updates an existing exception for a specified resource with a specified Config rule.
        Exceptions block auto remediation Config generates a remediation exception when a problem occurs running a
        remediation action for a specified resource. Remediation exceptions blocks auto-remediation until the exception
        is cleared. Manual remediation is recommended when placing an exception When placing an exception on an Amazon
        Web Services resource, it is recommended that remediation is set as manual remediation until the given Config
        rule for the specified resource evaluates the resource as NON_COMPLIANT. Once the resource has been evaluated as
        NON_COMPLIANT, you can add remediation exceptions and change the remediation type back from Manual to Auto if
        you want to use auto-remediation. Otherwise, using auto-remediation before a NON_COMPLIANT evaluation result can
        delete resources before the exception is applied. Exceptions can only be performed on non-compliant resources
        Placing an exception can only be performed on resources that are NON_COMPLIANT. If you use this A

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRemediationExceptions"),
            headers=[
                param[XAmzTargetPutRemediationExceptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_remediation_exceptions_error_mapper,
            request_options=request_options,
        )

    def put_resource_config(
        self, x_amz_target: XAmzTargetPutResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutResourceConfigErrorBody]:
        """Records the configuration state for the resource provided in the request. The configuration state of a
        resource is represented in Config as Configuration Items. Once this API records the configuration item, you can
        retrieve the list of configuration items for the custom resource type using existing Config APIs. The custom
        resource type must be registered with CloudFormation. This API accepts the configuration item registered with
        CloudFormation. When you call this API, Config only stores configuration state of the resource provided in the
        request. This API does not change or remediate the configuration of the resource. Write-only schema properites
        are not recorded as part of the published configuration item.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourceConfig"),
            headers=[
                param[XAmzTargetPutResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_resource_config_error_mapper,
            request_options=request_options,
        )

    def put_retention_configuration(
        self,
        x_amz_target: XAmzTargetPutRetentionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRetentionConfigurationErrorBody]:
        """Creates and updates the retention configuration with details about retention period (number of days) that
        Config stores your historical information. The API creates the RetentionConfiguration object and names the
        object as default. When you have a RetentionConfiguration object named default, calling the API modifies the
        default object. Currently, Config supports only one retention configuration per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRetentionConfiguration"),
            headers=[
                param[XAmzTargetPutRetentionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_retention_configuration_error_mapper,
            request_options=request_options,
        )

    def put_stored_query(
        self, x_amz_target: XAmzTargetPutStoredQueryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutStoredQueryErrorBody]:
        """Saves a new query or updates an existing saved query. The QueryName must be unique for a single Amazon Web
        Services account and a single Amazon Web Services Region. You can create upto 300 queries in a single Amazon Web
        Services account and a single Amazon Web Services Region. Tags are added at creation and cannot be updated
        PutStoredQuery is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already
        created. If a following request has different tags values, Config will ignore these differences and treat it as
        an idempotent request of the previous. In this case, tags will not be updated, even if they are different.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutStoredQuery"),
            headers=[
                param[XAmzTargetPutStoredQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_stored_query_error_mapper,
            request_options=request_options,
        )

    def select_aggregate_resource_config(
        self,
        x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SelectAggregateResourceConfigErrorBody]:
        """Accepts a structured query language (SQL) SELECT command and an aggregator to query configuration state of
        Amazon Web Services resources across multiple accounts and regions, performs the corresponding search, and
        returns resource configurations matching the properties. For more information about query components, see the
        Query Components section in the Config Developer Guide. If you run an aggregation query (i.e., using GROUP BY or
        using aggregate functions such as COUNT; e.g., SELECT resourceId, COUNT(*) WHERE resourceType = 'AWS::IAM::Role'
        GROUP BY resourceId) and do not specify the MaxResults or the Limit query parameters, the default page size is
        set to 500. If you run a non-aggregation query (i.e., not using GROUP BY or aggregate function; e.g., SELECT *
        WHERE resourceType = 'AWS::IAM::Role') and do not specify the MaxResults or the Limit query parameters, the
        default page size is set to 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SelectAggregateResourceConfig"),
            headers=[
                param[XAmzTargetSelectAggregateResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=select_aggregate_resource_config_error_mapper,
            request_options=request_options,
        )

    def select_resource_config(
        self, x_amz_target: XAmzTargetSelectResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SelectResourceConfigErrorBody]:
        """Accepts a structured query language (SQL) SELECT command, performs the corresponding search, and returns
        resource configurations matching the properties. For more information about query components, see the Query
        Components section in the Config Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SelectResourceConfig"),
            headers=[
                param[XAmzTargetSelectResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=select_resource_config_error_mapper,
            request_options=request_options,
        )

    def start_config_rules_evaluation(
        self,
        x_amz_target: XAmzTargetStartConfigRulesEvaluationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartConfigRulesEvaluationErrorBody]:
        """Runs an on-demand evaluation for the specified Config rules against the last known configuration state of the
        resources. Use StartConfigRulesEvaluation when you want to test that a rule you updated is working as expected.
        StartConfigRulesEvaluation does not re-record the latest configuration state for your resources. It re-runs an
        evaluation against the last known state of your resources. You can specify up to 25 Config rules per request. An
        existing StartConfigRulesEvaluation call for the specified rules must complete before you can call the API
        again. If you chose to have Config stream to an Amazon SNS topic, you will receive a ConfigRuleEvaluationStarted
        notification when the evaluation starts. You don't need to call the StartConfigRulesEvaluation API to run an
        evaluation for a new rule. When you create a rule, Config evaluates your resources against the rule
        automatically. The StartConfigRulesEvaluation API is useful if you want to run on-demand evaluations, such as
        the following example: You have a custom rule that evaluates your IAM resources every 24 hours. You update your
        Lambda function to add additional conditions to your rule. Instead of waiting for the next periodic eva

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartConfigRulesEvaluation"),
            headers=[
                param[XAmzTargetStartConfigRulesEvaluationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_config_rules_evaluation_error_mapper,
            request_options=request_options,
        )

    def start_configuration_recorder(
        self,
        x_amz_target: XAmzTargetStartConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartConfigurationRecorderErrorBody]:
        """Starts the customer managed configuration recorder. The customer managed configuration recorder will begin
        recording configuration changes for the resource types you specify. You must have created a delivery channel to
        successfully start the customer managed configuration recorder. You can use the PutDeliveryChannel operation to
        create a delivery channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartConfigurationRecorder"),
            headers=[
                param[XAmzTargetStartConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    def start_remediation_execution(
        self,
        x_amz_target: XAmzTargetStartRemediationExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartRemediationExecutionErrorBody]:
        """Runs an on-demand remediation for the specified Config rules against the last known remediation
        configuration. It runs an execution against the current state of your resources. Remediation execution is
        asynchronous. You can specify up to 100 resource keys per request. An existing StartRemediationExecution call
        for the specified resource keys must complete before you can call the API again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartRemediationExecution"),
            headers=[
                param[XAmzTargetStartRemediationExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_remediation_execution_error_mapper,
            request_options=request_options,
        )

    def start_resource_evaluation(
        self,
        x_amz_target: XAmzTargetStartResourceEvaluationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartResourceEvaluationErrorBody]:
        """Runs an on-demand evaluation for the specified resource to determine whether the resource details will comply
        with configured Config rules. You can also use it for evaluation purposes. Config recommends using an evaluation
        context. It runs an execution against the resource details with all of the Config rules in your account that
        match with the specified proactive mode and resource type. Ensure you have the cloudformation:DescribeType role
        setup to validate the resource type schema. You can find the Resource type schema in "Amazon Web Services public
        extensions" within the CloudFormation registry or with the following CLI commmand: aws cloudformation
        describe-type --type-name "AWS::S3::Bucket" --type RESOURCE. For more information, see Managing extensions
        through the CloudFormation registry and Amazon Web Services resource and property types reference in the
        CloudFormation User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartResourceEvaluation"),
            headers=[
                param[XAmzTargetStartResourceEvaluationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_resource_evaluation_error_mapper,
            request_options=request_options,
        )

    def stop_configuration_recorder(
        self,
        x_amz_target: XAmzTargetStopConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopConfigurationRecorderErrorBody]:
        """Stops the customer managed configuration recorder. The customer managed configuration recorder will stop
        recording configuration changes for the resource types you have specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopConfigurationRecorder"),
            headers=[
                param[XAmzTargetStopConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates the specified tags to a resource with the specified ResourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed. If existing tags are specified, however, then
        their values will be updated. When a resource is deleted, the tags associated with that resource are deleted as
        well.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncAwsConfigWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_aggregate_resource_config(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, BatchGetAggregateResourceConfigErrorBody]:
        """Returns the current configuration items for resources that are present in your Config aggregator. The
        operation also returns a list of resources that are not processed in the current request. If there are no
        unprocessed resources, the operation returns an empty unprocessedResourceIdentifiers list. The API does not
        return results for deleted resources. The API does not return tags and relationships.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetAggregateResourceConfig"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_aggregate_resource_config_error_mapper,
            request_options=request_options,
        )

    async def batch_get_resource_config(
        self,
        x_amz_target: XAmzTargetBatchGetResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetResourceConfigErrorBody]:
        """Returns the BaseConfigurationItem for one or more requested resources. The operation also returns a list of
        resources that are not processed in the current request. If there are no unprocessed resources, the operation
        returns an empty unprocessedResourceKeys list. The API does not return results for deleted resources. The API
        does not return any tags for the requested resources. This information is filtered out of the
        supplementaryConfiguration section of the API response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetResourceConfig"),
            headers=[
                param[XAmzTargetBatchGetResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_resource_config_error_mapper,
            request_options=request_options,
        )

    async def delete_aggregation_authorization(
        self,
        x_amz_target: XAmzTargetDeleteAggregationAuthorizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAggregationAuthorizationErrorBody]:
        """Deletes the authorization granted to the specified configuration aggregator account in a specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAggregationAuthorization"),
            headers=[
                param[XAmzTargetDeleteAggregationAuthorizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_aggregation_authorization_error_mapper,
            request_options=request_options,
        )

    async def delete_config_rule(
        self, x_amz_target: XAmzTargetDeleteConfigRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteConfigRuleErrorBody]:
        """Deletes the specified Config rule and all of its evaluation results. Config sets the state of a rule to
        DELETING until the deletion is complete. You cannot update a rule while it is in this state. If you make a
        PutConfigRule or DeleteConfigRule request for the rule, you will receive a ResourceInUseException. You can check
        the state of a rule by using the DescribeConfigRules request. Recommendation: Consider excluding the
        AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will
        not be recorde

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConfigRule"),
            headers=[
                param[XAmzTargetDeleteConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_config_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_configuration_aggregator(
        self,
        x_amz_target: XAmzTargetDeleteConfigurationAggregatorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteConfigurationAggregatorErrorBody]:
        """Deletes the specified configuration aggregator and the aggregated data associated with the aggregator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConfigurationAggregator"),
            headers=[
                param[XAmzTargetDeleteConfigurationAggregatorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_configuration_aggregator_error_mapper,
            request_options=request_options,
        )

    async def delete_configuration_recorder(
        self,
        x_amz_target: XAmzTargetDeleteConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteConfigurationRecorderErrorBody]:
        """Deletes the customer managed configuration recorder. This operation does not delete the configuration
        information that was previously recorded. You will be able to access the previously recorded information by
        using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config
        console until you have created a new customer managed configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConfigurationRecorder"),
            headers=[
                param[XAmzTargetDeleteConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    async def delete_conformance_pack(
        self,
        x_amz_target: XAmzTargetDeleteConformancePackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteConformancePackErrorBody]:
        """Deletes the specified conformance pack and all the Config rules, remediation actions, and all evaluation
        results within that conformance pack. Config sets the conformance pack to DELETE_IN_PROGRESS until the deletion
        is complete. You cannot update a conformance pack while it is in this state. Recommendation: Consider excluding
        the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete. During the time when recording is disabled for AWS::Config::ResourceCompliance, rule evaluations will
        not be recorded in the associated resource’s history.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConformancePack"),
            headers=[
                param[XAmzTargetDeleteConformancePackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_conformance_pack_error_mapper,
            request_options=request_options,
        )

    async def delete_delivery_channel(
        self,
        x_amz_target: XAmzTargetDeleteDeliveryChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDeliveryChannelErrorBody]:
        """Deletes the delivery channel. Before you can delete the delivery channel, you must stop the customer managed
        configuration recorder. You can use the StopConfigurationRecorder operation to stop the customer managed
        configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteDeliveryChannel"),
            headers=[
                param[XAmzTargetDeleteDeliveryChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_delivery_channel_error_mapper,
            request_options=request_options,
        )

    async def delete_evaluation_results(
        self,
        x_amz_target: XAmzTargetDeleteEvaluationResultsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEvaluationResultsErrorBody]:
        """Deletes the evaluation results for the specified Config rule. You can specify one Config rule per request.
        After you delete the evaluation results, you can call the StartConfigRulesEvaluation API to start evaluating
        your Amazon Web Services resources against the rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteEvaluationResults"),
            headers=[
                param[XAmzTargetDeleteEvaluationResultsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_evaluation_results_error_mapper,
            request_options=request_options,
        )

    async def delete_organization_config_rule(
        self,
        x_amz_target: XAmzTargetDeleteOrganizationConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteOrganizationConfigRuleErrorBody]:
        """Deletes the specified organization Config rule and all of its evaluation results from all member accounts in
        that organization. Only a management account and a delegated administrator account can delete an organization
        Config rule. When calling this API with a delegated administrator, you must ensure Organizations
        ListDelegatedAdministrator permissions are added. Config sets the state of a rule to DELETE_IN_PROGRESS until
        the deletion is complete. You cannot update a rule while it is in this state. Recommendation: Consider excluding
        the AWS::Config::ResourceCompliance resource type from recording before deleting rules Deleting rules creates
        configuration items (CIs) for AWS::Config::ResourceCompliance that can affect your costs for the configuration
        recorder. If you are deleting rules which evaluate a large number of resource types, this can lead to a spike in
        the number of CIs recorded. To avoid the associated costs, you can opt to disable recording for the
        AWS::Config::ResourceCompliance resource type before deleting rules, and re-enable recording after the rules
        have been deleted. However, since deleting rules is an asynchronous process, it might take an hour or more to
        complete

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteOrganizationConfigRule"),
            headers=[
                param[XAmzTargetDeleteOrganizationConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_organization_config_rule_error_mapper,
            request_options=request_options,
        )

    async def delete_organization_conformance_pack(
        self,
        x_amz_target: XAmzTargetDeleteOrganizationConformancePackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteOrganizationConformancePackErrorBody]:
        """Deletes the specified organization conformance pack and all of the Config rules and remediation actions from
        all member accounts in that organization. Only a management account or a delegated administrator account can
        delete an organization conformance pack. When calling this API with a delegated administrator, you must ensure
        Organizations ListDelegatedAdministrator permissions are added. Config sets the state of a conformance pack to
        DELETE_IN_PROGRESS until the deletion is complete. You cannot update a conformance pack while it is in this
        state. Recommendation: Consider excluding the AWS::Config::ResourceCompliance resource type from recording
        before deleting rules Deleting rules creates configuration items (CIs) for AWS::Config::ResourceCompliance that
        can affect your costs for the configuration recorder. If you are deleting rules which evaluate a large number of
        resource types, this can lead to a spike in the number of CIs recorded. To avoid the associated costs, you can
        opt to disable recording for the AWS::Config::ResourceCompliance resource type before deleting rules, and
        re-enable recording after the rules have been deleted. However, since deleting rules is an asynchronous

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteOrganizationConformancePack"),
            headers=[
                param[XAmzTargetDeleteOrganizationConformancePackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_organization_conformance_pack_error_mapper,
            request_options=request_options,
        )

    async def delete_pending_aggregation_request(
        self,
        x_amz_target: XAmzTargetDeletePendingAggregationRequestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePendingAggregationRequestErrorBody]:
        """Deletes pending authorization requests for a specified aggregator account in a specified region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePendingAggregationRequest"),
            headers=[
                param[XAmzTargetDeletePendingAggregationRequestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_pending_aggregation_request_error_mapper,
            request_options=request_options,
        )

    async def delete_remediation_configuration(
        self,
        x_amz_target: XAmzTargetDeleteRemediationConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRemediationConfigurationErrorBody]:
        """Deletes the remediation configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRemediationConfiguration"),
            headers=[
                param[XAmzTargetDeleteRemediationConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_remediation_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetDeleteRemediationExceptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRemediationExceptionsErrorBody]:
        """Deletes one or more remediation exceptions mentioned in the resource keys. Config generates a remediation
        exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions
        blocks auto-remediation until the exception is cleared.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRemediationExceptions"),
            headers=[
                param[XAmzTargetDeleteRemediationExceptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_remediation_exceptions_error_mapper,
            request_options=request_options,
        )

    async def delete_resource_config(
        self,
        x_amz_target: XAmzTargetDeleteResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourceConfigErrorBody]:
        """Records the configuration state for a custom resource that has been deleted. This API records a new
        ConfigurationItem with a ResourceDeleted status. You can retrieve the ConfigurationItems recorded for this
        resource in your Config History.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteResourceConfig"),
            headers=[
                param[XAmzTargetDeleteResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_resource_config_error_mapper,
            request_options=request_options,
        )

    async def delete_retention_configuration(
        self,
        x_amz_target: XAmzTargetDeleteRetentionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRetentionConfigurationErrorBody]:
        """Deletes the retention configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRetentionConfiguration"),
            headers=[
                param[XAmzTargetDeleteRetentionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_retention_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_stored_query(
        self,
        x_amz_target: XAmzTargetDeleteStoredQueryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteStoredQueryErrorBody]:
        """Deletes the stored query for a single Amazon Web Services account and a single Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteStoredQuery"),
            headers=[
                param[XAmzTargetDeleteStoredQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_stored_query_error_mapper,
            request_options=request_options,
        )

    async def deliver_config_snapshot(
        self,
        x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeliverConfigSnapshotErrorBody]:
        """Schedules delivery of a configuration snapshot to the Amazon S3 bucket in the specified delivery channel.
        After the delivery has started, Config sends the following notifications using an Amazon SNS topic that you have
        specified. Notification of the start of the delivery. Notification of the completion of the delivery, if the
        delivery was successfully completed. Notification of delivery failure, if the delivery failed.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeliverConfigSnapshot"),
            headers=[
                param[XAmzTargetDeliverConfigSnapshotOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deliver_config_snapshot_error_mapper,
            request_options=request_options,
        )

    async def describe_aggregate_compliance_by_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAggregateComplianceByConfigRulesErrorBody]:
        """Returns a list of compliant and noncompliant rules with the number of resources for compliant and
        noncompliant rules. Does not display rules that do not have compliance results. The results can return an empty
        result page, but if you have a nextToken, the results are displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAggregateComplianceByConfigRules"),
            headers=[
                param[XAmzTargetDescribeAggregateComplianceByConfigRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_aggregate_compliance_by_config_rules_error_mapper,
            request_options=request_options,
        )

    async def describe_aggregate_compliance_by_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAggregateComplianceByConformancePacksErrorBody]:
        """Returns a list of the existing and deleted conformance packs and their associated compliance status with the
        count of compliant and noncompliant Config rules within each conformance pack. Also returns the total rule count
        which includes compliant rules, noncompliant rules, and rules that cannot be evaluated due to insufficient data.
        The results can return an empty result page, but if you have a nextToken, the results are displayed on the next
        page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAggregateComplianceByConformancePacks"),
            headers=[
                param[XAmzTargetDescribeAggregateComplianceByConformancePacksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_aggregate_compliance_by_conformance_packs_error_mapper,
            request_options=request_options,
        )

    async def describe_aggregation_authorizations(
        self,
        x_amz_target: XAmzTargetDescribeAggregationAuthorizationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAggregationAuthorizationsErrorBody]:
        """Returns a list of authorizations granted to various aggregator accounts and regions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAggregationAuthorizations"),
            headers=[
                param[XAmzTargetDescribeAggregationAuthorizationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_aggregation_authorizations_error_mapper,
            request_options=request_options,
        )

    async def describe_compliance_by_config_rule(
        self,
        x_amz_target: XAmzTargetDescribeComplianceByConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeComplianceByConfigRuleErrorBody]:
        """Indicates whether the specified Config rules are compliant. If a rule is noncompliant, this operation returns
        the number of Amazon Web Services resources that do not comply with the rule. A rule is compliant if all of the
        evaluated resources comply with it. It is noncompliant if any of these resources do not comply. If Config has no
        current evaluation results for the rule, it returns INSUFFICIENT_DATA. This result might indicate one of the
        following conditions: Config has never invoked an evaluation for the rule. To check whether it has, use the
        DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime.
        The rule's Lambda function is failing to send evaluation results to Config. Verify that the role you assigned to
        your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom rule, verify
        that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda function has
        returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or removed from
        the rule's scope.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeComplianceByConfigRule"),
            headers=[
                param[XAmzTargetDescribeComplianceByConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_compliance_by_config_rule_error_mapper,
            request_options=request_options,
        )

    async def describe_compliance_by_resource(
        self,
        x_amz_target: XAmzTargetDescribeComplianceByResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeComplianceByResourceErrorBody]:
        """Indicates whether the specified Amazon Web Services resources are compliant. If a resource is noncompliant,
        this operation returns the number of Config rules that the resource does not comply with. A resource is
        compliant if it complies with all the Config rules that evaluate it. It is noncompliant if it does not comply
        with one or more of these rules. If Config has no current evaluation results for the resource, it returns
        INSUFFICIENT_DATA. This result might indicate one of the following conditions about the rules that evaluate the
        resource: Config has never invoked an evaluation for the rule. To check whether it has, use the
        DescribeConfigRuleEvaluationStatus action to get the LastSuccessfulInvocationTime and LastFailedInvocationTime.
        The rule's Lambda function is failing to send evaluation results to Config. Verify that the role that you
        assigned to your configuration recorder includes the config:PutEvaluations permission. If the rule is a custom
        rule, verify that the Lambda execution role includes the config:PutEvaluations permission. The rule's Lambda
        function has returned NOT_APPLICABLE for all evaluation results. This can occur if the resources were deleted or
        removed from

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeComplianceByResource"),
            headers=[
                param[XAmzTargetDescribeComplianceByResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_compliance_by_resource_error_mapper,
            request_options=request_options,
        )

    async def describe_config_rule_evaluation_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigRuleEvaluationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigRuleEvaluationStatusErrorBody]:
        """Returns status information for each of your Config managed rules. The status includes information such as the
        last time Config invoked the rule, the last time Config failed to invoke the rule, and the related error for the
        last failure.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigRuleEvaluationStatus"),
            headers=[
                param[XAmzTargetDescribeConfigRuleEvaluationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_config_rule_evaluation_status_error_mapper,
            request_options=request_options,
        )

    async def describe_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeConfigRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigRulesErrorBody]:
        """Returns details about your Config rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigRules"),
            headers=[
                param[XAmzTargetDescribeConfigRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_config_rules_error_mapper,
            request_options=request_options,
        )

    async def describe_configuration_aggregator_sources_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationAggregatorSourcesStatusErrorBody]:
        """Returns status information for sources within an aggregator. The status includes information about the last
        time Config verified authorization between the source account and an aggregator account. In case of a failure,
        the status contains the related error code or message.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationAggregatorSourcesStatus"),
            headers=[
                param[XAmzTargetDescribeConfigurationAggregatorSourcesStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_configuration_aggregator_sources_status_error_mapper,
            request_options=request_options,
        )

    async def describe_configuration_aggregators(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationAggregatorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationAggregatorsErrorBody]:
        """Returns the details of one or more configuration aggregators. If the configuration aggregator is not
        specified, this operation returns the details for all the configuration aggregators associated with the account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationAggregators"),
            headers=[
                param[XAmzTargetDescribeConfigurationAggregatorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_configuration_aggregators_error_mapper,
            request_options=request_options,
        )

    async def describe_configuration_recorder_status(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationRecorderStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationRecorderStatusErrorBody]:
        """Returns the current status of the configuration recorder you specify as well as the status of the last
        recording event for the configuration recorders. For a detailed status of recording events over time, add your
        Config events to Amazon CloudWatch metrics and use CloudWatch metrics. If a configuration recorder is not
        specified, this operation returns the status for the customer managed configuration recorder configured for the
        account, if applicable. When making a request to this operation, you can only specify one configuration
        recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationRecorderStatus"),
            headers=[
                param[XAmzTargetDescribeConfigurationRecorderStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_configuration_recorder_status_error_mapper,
            request_options=request_options,
        )

    async def describe_configuration_recorders(
        self,
        x_amz_target: XAmzTargetDescribeConfigurationRecordersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConfigurationRecordersErrorBody]:
        """Returns details for the configuration recorder you specify. If a configuration recorder is not specified,
        this operation returns details for the customer managed configuration recorder configured for the account, if
        applicable. When making a request to this operation, you can only specify one configuration recorder.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConfigurationRecorders"),
            headers=[
                param[XAmzTargetDescribeConfigurationRecordersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_configuration_recorders_error_mapper,
            request_options=request_options,
        )

    async def describe_conformance_pack_compliance(
        self,
        x_amz_target: XAmzTargetDescribeConformancePackComplianceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConformancePackComplianceErrorBody]:
        """Returns compliance details for each rule in that conformance pack. You must provide exact rule names.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConformancePackCompliance"),
            headers=[
                param[XAmzTargetDescribeConformancePackComplianceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_conformance_pack_compliance_error_mapper,
            request_options=request_options,
        )

    async def describe_conformance_pack_status(
        self,
        x_amz_target: XAmzTargetDescribeConformancePackStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConformancePackStatusErrorBody]:
        """Provides one or more conformance packs deployment status. If there are no conformance packs then you will see
        an empty result.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConformancePackStatus"),
            headers=[
                param[XAmzTargetDescribeConformancePackStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_conformance_pack_status_error_mapper,
            request_options=request_options,
        )

    async def describe_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeConformancePacksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeConformancePacksErrorBody]:
        """Returns a list of one or more conformance packs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeConformancePacks"),
            headers=[
                param[XAmzTargetDescribeConformancePacksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_conformance_packs_error_mapper,
            request_options=request_options,
        )

    async def describe_delivery_channel_status(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryChannelStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliveryChannelStatusErrorBody]:
        """Returns the current status of the specified delivery channel. If a delivery channel is not specified, this
        operation returns the current status of all delivery channels associated with the account. Currently, you can
        specify only one delivery channel per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveryChannelStatus"),
            headers=[
                param[XAmzTargetDescribeDeliveryChannelStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_delivery_channel_status_error_mapper,
            request_options=request_options,
        )

    async def describe_delivery_channels(
        self,
        x_amz_target: XAmzTargetDescribeDeliveryChannelsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDeliveryChannelsErrorBody]:
        """Returns details about the specified delivery channel. If a delivery channel is not specified, this operation
        returns the details of all delivery channels associated with the account. Currently, you can specify only one
        delivery channel per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeDeliveryChannels"),
            headers=[
                param[XAmzTargetDescribeDeliveryChannelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_delivery_channels_error_mapper,
            request_options=request_options,
        )

    async def describe_organization_config_rule_statuses(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationConfigRuleStatusesErrorBody]:
        """Provides organization Config rule deployment status for an organization. The status is not considered
        successful until organization Config rule is successfully deployed in all the member accounts with an exception
        of excluded accounts. When you specify the limit and the next token, you receive a paginated response. Limit and
        next token are not applicable if you specify organization Config rule names. It is only applicable, when you
        request all the organization Config rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrganizationConfigRuleStatuses"),
            headers=[
                param[XAmzTargetDescribeOrganizationConfigRuleStatusesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_organization_config_rule_statuses_error_mapper,
            request_options=request_options,
        )

    async def describe_organization_config_rules(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConfigRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationConfigRulesErrorBody]:
        """Returns a list of organization Config rules. When you specify the limit and the next token, you receive a
        paginated response. Limit and next token are not applicable if you specify organization Config rule names. It is
        only applicable, when you request all the organization Config rules. For accounts within an organization If you
        deploy an organizational rule or conformance pack in an organization administrator account, and then establish a
        delegated administrator and deploy an organizational rule or conformance pack in the delegated administrator
        account, you won't be able to see the organizational rule or conformance pack in the organization administrator
        account from the delegated administrator account or see the organizational rule or conformance pack in the
        delegated administrator account from organization administrator account. The DescribeOrganizationConfigRules and
        DescribeOrganizationConformancePacks APIs can only see and interact with the organization-related resource that
        were deployed from within the account calling those APIs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrganizationConfigRules"),
            headers=[
                param[XAmzTargetDescribeOrganizationConfigRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_organization_config_rules_error_mapper,
            request_options=request_options,
        )

    async def describe_organization_conformance_pack_statuses(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConformancePackStatusesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationConformancePackStatusesErrorBody]:
        """Provides organization conformance pack deployment status for an organization. The status is not considered
        successful until organization conformance pack is successfully deployed in all the member accounts with an
        exception of excluded accounts. When you specify the limit and the next token, you receive a paginated response.
        Limit and next token are not applicable if you specify organization conformance pack names. They are only
        applicable, when you request all the organization conformance packs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrganizationConformancePackStatuses"),
            headers=[
                param[XAmzTargetDescribeOrganizationConformancePackStatusesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_organization_conformance_pack_statuses_error_mapper,
            request_options=request_options,
        )

    async def describe_organization_conformance_packs(
        self,
        x_amz_target: XAmzTargetDescribeOrganizationConformancePacksOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeOrganizationConformancePacksErrorBody]:
        """Returns a list of organization conformance packs. When you specify the limit and the next token, you receive
        a paginated response. Limit and next token are not applicable if you specify organization conformance packs
        names. They are only applicable, when you request all the organization conformance packs. For accounts within an
        organization If you deploy an organizational rule or conformance pack in an organization administrator account,
        and then establish a delegated administrator and deploy an organizational rule or conformance pack in the
        delegated administrator account, you won't be able to see the organizational rule or conformance pack in the
        organization administrator account from the delegated administrator account or see the organizational rule or
        conformance pack in the delegated administrator account from organization administrator account. The
        DescribeOrganizationConfigRules and DescribeOrganizationConformancePacks APIs can only see and interact with the
        organization-related resource that were deployed from within the account calling those APIs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeOrganizationConformancePacks"),
            headers=[
                param[XAmzTargetDescribeOrganizationConformancePacksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_organization_conformance_packs_error_mapper,
            request_options=request_options,
        )

    async def describe_pending_aggregation_requests(
        self,
        x_amz_target: XAmzTargetDescribePendingAggregationRequestsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePendingAggregationRequestsErrorBody]:
        """Returns a list of all pending aggregation requests.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePendingAggregationRequests"),
            headers=[
                param[XAmzTargetDescribePendingAggregationRequestsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_pending_aggregation_requests_error_mapper,
            request_options=request_options,
        )

    async def describe_remediation_configurations(
        self,
        x_amz_target: XAmzTargetDescribeRemediationConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the details of one or more remediation configurations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRemediationConfigurations"),
            headers=[
                param[XAmzTargetDescribeRemediationConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetDescribeRemediationExceptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRemediationExceptionsErrorBody]:
        """Returns the details of one or more remediation exceptions. A detailed view of a remediation exception for a
        set of resources that includes an explanation of an exception and the time when the exception will be deleted.
        When you specify the limit and the next token, you receive a paginated response. Config generates a remediation
        exception when a problem occurs executing a remediation action to a specific resource. Remediation exceptions
        blocks auto-remediation until the exception is cleared. When you specify the limit and the next token, you
        receive a paginated response. Limit and next token are not applicable if you request resources in batch. It is
        only applicable, when you request all resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRemediationExceptions"),
            headers=[
                param[XAmzTargetDescribeRemediationExceptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_remediation_exceptions_error_mapper,
            request_options=request_options,
        )

    async def describe_remediation_execution_status(
        self,
        x_amz_target: XAmzTargetDescribeRemediationExecutionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRemediationExecutionStatusErrorBody]:
        """Provides a detailed view of a Remediation Execution for a set of resources including state, timestamps for
        when steps for the remediation execution occur, and any error messages for steps that have failed. When you
        specify the limit and the next token, you receive a paginated response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRemediationExecutionStatus"),
            headers=[
                param[XAmzTargetDescribeRemediationExecutionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_remediation_execution_status_error_mapper,
            request_options=request_options,
        )

    async def describe_retention_configurations(
        self,
        x_amz_target: XAmzTargetDescribeRetentionConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRetentionConfigurationsErrorBody]:
        """Returns the details of one or more retention configurations. If the retention configuration name is not
        specified, this operation returns the details for all the retention configurations for that account. Currently,
        Config supports only one retention configuration per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRetentionConfigurations"),
            headers=[
                param[XAmzTargetDescribeRetentionConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_retention_configurations_error_mapper,
            request_options=request_options,
        )

    async def get_aggregate_compliance_details_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateComplianceDetailsByConfigRuleErrorBody]:
        """Returns the evaluation results for the specified Config rule for a specific resource in a rule. The results
        indicate which Amazon Web Services resources were evaluated by the rule, when each resource was last evaluated,
        and whether each resource complies with the rule. The results can return an empty result page. But if you have a
        nextToken, the results are displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateComplianceDetailsByConfigRule"),
            headers=[
                param[XAmzTargetGetAggregateComplianceDetailsByConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_aggregate_compliance_details_by_config_rule_error_mapper,
            request_options=request_options,
        )

    async def get_aggregate_config_rule_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateConfigRuleComplianceSummaryErrorBody]:
        """Returns the number of compliant and noncompliant rules for one or more accounts and regions in an aggregator.
        The results can return an empty result page, but if you have a nextToken, the results are displayed on the next
        page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateConfigRuleComplianceSummary"),
            headers=[
                param[XAmzTargetGetAggregateConfigRuleComplianceSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_aggregate_config_rule_compliance_summary_error_mapper,
            request_options=request_options,
        )

    async def get_aggregate_conformance_pack_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateConformancePackComplianceSummaryErrorBody]:
        """Returns the count of compliant and noncompliant conformance packs across all Amazon Web Services accounts and
        Amazon Web Services Regions in an aggregator. You can filter based on Amazon Web Services account ID or Amazon
        Web Services Region. The results can return an empty result page, but if you have a nextToken, the results are
        displayed on the next page.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateConformancePackComplianceSummary"),
            headers=[
                param[XAmzTargetGetAggregateConformancePackComplianceSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_aggregate_conformance_pack_compliance_summary_error_mapper,
            request_options=request_options,
        )

    async def get_aggregate_discovered_resource_counts(
        self,
        x_amz_target: XAmzTargetGetAggregateDiscoveredResourceCountsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateDiscoveredResourceCountsErrorBody]:
        """Returns the resource counts across accounts and regions that are present in your Config aggregator. You can
        request the resource counts by providing filters and GroupByKey. For example, if the input contains accountID
        12345678910 and region us-east-1 in filters, the API returns the count of resources in account ID 12345678910
        and region us-east-1. If the input contains ACCOUNT_ID as a GroupByKey, the API returns resource counts for all
        source accounts that are present in your aggregator.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateDiscoveredResourceCounts"),
            headers=[
                param[XAmzTargetGetAggregateDiscoveredResourceCountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_aggregate_discovered_resource_counts_error_mapper,
            request_options=request_options,
        )

    async def get_aggregate_resource_config(
        self,
        x_amz_target: XAmzTargetGetAggregateResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetAggregateResourceConfigErrorBody]:
        """Returns configuration item that is aggregated for your specific resource in a specific source account and
        region. The API does not return results for deleted resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetAggregateResourceConfig"),
            headers=[
                param[XAmzTargetGetAggregateResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_aggregate_resource_config_error_mapper,
            request_options=request_options,
        )

    async def get_compliance_details_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetComplianceDetailsByConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComplianceDetailsByConfigRuleErrorBody]:
        """Returns the evaluation results for the specified Config rule. The results indicate which Amazon Web Services
        resources were evaluated by the rule, when each resource was last evaluated, and whether each resource complies
        with the rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceDetailsByConfigRule"),
            headers=[
                param[XAmzTargetGetComplianceDetailsByConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_compliance_details_by_config_rule_error_mapper,
            request_options=request_options,
        )

    async def get_compliance_details_by_resource(
        self,
        x_amz_target: XAmzTargetGetComplianceDetailsByResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComplianceDetailsByResourceErrorBody]:
        """Returns the evaluation results for the specified Amazon Web Services resource. The results indicate which
        Config rules were used to evaluate the resource, when each rule was last invoked, and whether the resource
        complies with each rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceDetailsByResource"),
            headers=[
                param[XAmzTargetGetComplianceDetailsByResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_compliance_details_by_resource_error_mapper,
            request_options=request_options,
        )

    async def get_compliance_summary_by_config_rule(
        self,
        x_amz_target: XAmzTargetGetComplianceSummaryByConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the number of Config rules that are compliant and noncompliant, up to a maximum of 25 for each.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceSummaryByConfigRule"),
            headers=[
                param[XAmzTargetGetComplianceSummaryByConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_compliance_summary_by_resource_type(
        self,
        x_amz_target: XAmzTargetGetComplianceSummaryByResourceTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComplianceSummaryByResourceTypeErrorBody]:
        """Returns the number of resources that are compliant and the number that are noncompliant. You can specify one
        or more resource types to get these numbers for each resource type. The maximum number returned is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComplianceSummaryByResourceType"),
            headers=[
                param[XAmzTargetGetComplianceSummaryByResourceTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_compliance_summary_by_resource_type_error_mapper,
            request_options=request_options,
        )

    async def get_conformance_pack_compliance_details(
        self,
        x_amz_target: XAmzTargetGetConformancePackComplianceDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetConformancePackComplianceDetailsErrorBody]:
        """Returns compliance details of a conformance pack for all Amazon Web Services resources that are monitered by
        conformance pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetConformancePackComplianceDetails"),
            headers=[
                param[XAmzTargetGetConformancePackComplianceDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_conformance_pack_compliance_details_error_mapper,
            request_options=request_options,
        )

    async def get_conformance_pack_compliance_summary(
        self,
        x_amz_target: XAmzTargetGetConformancePackComplianceSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetConformancePackComplianceSummaryErrorBody]:
        """Returns compliance details for the conformance pack based on the cumulative compliance results of all the
        rules in that conformance pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetConformancePackComplianceSummary"),
            headers=[
                param[XAmzTargetGetConformancePackComplianceSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_conformance_pack_compliance_summary_error_mapper,
            request_options=request_options,
        )

    async def get_custom_rule_policy(
        self,
        x_amz_target: XAmzTargetGetCustomRulePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCustomRulePolicyErrorBody]:
        """Returns the policy definition containing the logic for your Config Custom Policy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCustomRulePolicy"),
            headers=[
                param[XAmzTargetGetCustomRulePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_custom_rule_policy_error_mapper,
            request_options=request_options,
        )

    async def get_discovered_resource_counts(
        self,
        x_amz_target: XAmzTargetGetDiscoveredResourceCountsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetDiscoveredResourceCountsErrorBody]:
        """Returns the resource types, the number of each resource type, and the total number of resources that Config
        is recording in this region for your Amazon Web Services account. Example Config is recording three resource
        types in the US East (Ohio) Region for your account: 25 EC2 instances, 20 IAM users, and 15 S3 buckets. You make
        a call to the GetDiscoveredResourceCounts action and specify that you want all resource types. Config returns
        the following: The resource types (EC2 instances, IAM users, and S3 buckets). The number of each resource type
        (25, 20, and 15). The total number of all resources (60). The response is paginated. By default, Config lists
        100 ResourceCount objects on each page. You can customize this number with the limit parameter. The response
        includes a nextToken string. To get the next page of results, run the request again and specify the string for
        the nextToken parameter. If you make a call to the GetDiscoveredResourceCounts action, you might not immediately
        receive resource counts in the following situations: You are a new Config customer. You just enabled resource
        recording. It might take a few minutes for Config to record and count your resources. Wait a few

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDiscoveredResourceCounts"),
            headers=[
                param[XAmzTargetGetDiscoveredResourceCountsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_discovered_resource_counts_error_mapper,
            request_options=request_options,
        )

    async def get_organization_config_rule_detailed_status(
        self,
        x_amz_target: XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOrganizationConfigRuleDetailedStatusErrorBody]:
        """Returns detailed status for each member account within an organization for a given organization Config rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOrganizationConfigRuleDetailedStatus"),
            headers=[
                param[XAmzTargetGetOrganizationConfigRuleDetailedStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_organization_config_rule_detailed_status_error_mapper,
            request_options=request_options,
        )

    async def get_organization_conformance_pack_detailed_status(
        self,
        x_amz_target: XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOrganizationConformancePackDetailedStatusErrorBody]:
        """Returns detailed status for each member account within an organization for a given organization conformance
        pack.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOrganizationConformancePackDetailedStatus"),
            headers=[
                param[XAmzTargetGetOrganizationConformancePackDetailedStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_organization_conformance_pack_detailed_status_error_mapper,
            request_options=request_options,
        )

    async def get_organization_custom_rule_policy(
        self,
        x_amz_target: XAmzTargetGetOrganizationCustomRulePolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOrganizationCustomRulePolicyErrorBody]:
        """Returns the policy definition containing the logic for your organization Config Custom Policy rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOrganizationCustomRulePolicy"),
            headers=[
                param[XAmzTargetGetOrganizationCustomRulePolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_organization_custom_rule_policy_error_mapper,
            request_options=request_options,
        )

    async def get_resource_config_history(
        self,
        x_amz_target: XAmzTargetGetResourceConfigHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourceConfigHistoryErrorBody]:
        """For accurate reporting on the compliance status, you must record the AWS::Config::ResourceCompliance resource
        type. For more information, see Recording Amazon Web Services Resources in the Config Resources Developer Guide.
        Returns a list of configurations items (CIs) for the specified resource. Contents The list contains details
        about each state of the resource during the specified time interval. If you specified a retention period to
        retain your CIs between a minimum of 30 days and a maximum of 7 years (2557 days), Config returns the CIs for
        the specified retention period. Pagination The response is paginated. By default, Config returns a limit of 10
        configuration items per page. You can customize this number with the limit parameter. The response includes a
        nextToken string. To get the next page of results, run the request again and specify the string for the
        nextToken parameter. Each call to the API is limited to span a duration of seven days. It is likely that the
        number of records returned is smaller than the specified limit. In such cases, you can make another call, using
        the nextToken.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourceConfigHistory"),
            headers=[
                param[XAmzTargetGetResourceConfigHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_config_history_error_mapper,
            request_options=request_options,
        )

    async def get_resource_evaluation_summary(
        self,
        x_amz_target: XAmzTargetGetResourceEvaluationSummaryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetResourceEvaluationSummaryErrorBody]:
        """Returns a summary of resource evaluation for the specified resource evaluation ID from the proactive rules
        that were run. The results indicate which evaluation context was used to evaluate the rules, which resource
        details were evaluated, the evaluation mode that was run, and whether the resource details comply with the
        configuration of the proactive rules. To see additional information about the evaluation result, such as which
        rule flagged a resource as NON_COMPLIANT, use the GetComplianceDetailsByResource API. For more information, see
        the Examples section.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetResourceEvaluationSummary"),
            headers=[
                param[XAmzTargetGetResourceEvaluationSummaryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_resource_evaluation_summary_error_mapper,
            request_options=request_options,
        )

    async def get_stored_query(
        self, x_amz_target: XAmzTargetGetStoredQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetStoredQueryErrorBody]:
        """Returns the details of a specific stored query.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetStoredQuery"),
            headers=[
                param[XAmzTargetGetStoredQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_stored_query_error_mapper,
            request_options=request_options,
        )

    async def list_aggregate_discovered_resources(
        self,
        x_amz_target: XAmzTargetListAggregateDiscoveredResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAggregateDiscoveredResourcesErrorBody]:
        """Accepts a resource type and returns a list of resource identifiers that are aggregated for a specific
        resource type across accounts and regions. A resource identifier includes the resource type, ID, (if available)
        the custom resource name, source account, and source region. You can narrow the results to include only
        resources that have specific resource IDs, or a resource name, or source account ID, or source region. For
        example, if the input consists of accountID 12345678910 and the region is us-east-1 for resource type
        AWS::EC2::Instance then the API returns all the EC2 instance identifiers of accountID 12345678910 and region
        us-east-1.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAggregateDiscoveredResources"),
            headers=[
                param[XAmzTargetListAggregateDiscoveredResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_aggregate_discovered_resources_error_mapper,
            request_options=request_options,
        )

    async def list_conformance_pack_compliance_scores(
        self,
        x_amz_target: XAmzTargetListConformancePackComplianceScoresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListConformancePackComplianceScoresErrorBody]:
        """Returns a list of conformance pack compliance scores. A compliance score is the percentage of the number of
        compliant rule-resource combinations in a conformance pack compared to the number of total possible
        rule-resource combinations in the conformance pack. This metric provides you with a high-level view of the
        compliance state of your conformance packs. You can use it to identify, investigate, and understand the level of
        compliance in your conformance packs. Conformance packs with no evaluation results will have a compliance score
        of INSUFFICIENT_DATA.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListConformancePackComplianceScores"),
            headers=[
                param[XAmzTargetListConformancePackComplianceScoresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_conformance_pack_compliance_scores_error_mapper,
            request_options=request_options,
        )

    async def list_discovered_resources(
        self,
        x_amz_target: XAmzTargetListDiscoveredResourcesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDiscoveredResourcesErrorBody]:
        """Returns a list of resource resource identifiers for the specified resource types for the resources of that
        type. A resource identifier includes the resource type, ID, and (if available) the custom resource name. The
        results consist of resources that Config has discovered, including those that Config is not currently recording.
        You can narrow the results to include only resources that have specific resource IDs or a resource name. You can
        specify either resource IDs or a resource name, but not both, in the same request. CloudFormation stack
        recording behavior in Config When a CloudFormation stack fails to create (for example, it enters the
        ROLLBACK_FAILED state), Config does not record a configuration item (CI) for that stack. Configuration items are
        only recorded for stacks that reach the following states: CREATE_COMPLETE UPDATE_COMPLETE
        UPDATE_ROLLBACK_COMPLETE UPDATE_ROLLBACK_FAILED DELETE_FAILED DELETE_COMPLETE Because no CI is created for a
        failed stack creation, you won't see configuration history for that stack in Config, even after the stack is
        deleted. This helps make sure that Config only tracks resources that were successfully provisioned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDiscoveredResources"),
            headers=[
                param[XAmzTargetListDiscoveredResourcesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_discovered_resources_error_mapper,
            request_options=request_options,
        )

    async def list_resource_evaluations(
        self,
        x_amz_target: XAmzTargetListResourceEvaluationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceEvaluationsErrorBody]:
        """Returns a list of proactive resource evaluations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListResourceEvaluations"),
            headers=[
                param[XAmzTargetListResourceEvaluationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_resource_evaluations_error_mapper,
            request_options=request_options,
        )

    async def list_stored_queries(
        self,
        x_amz_target: XAmzTargetListStoredQueriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListStoredQueriesErrorBody]:
        """Lists the stored queries for a single Amazon Web Services account and a single Amazon Web Services Region.
        The default is 100.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListStoredQueries"),
            headers=[
                param[XAmzTargetListStoredQueriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_stored_queries_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """List the tags for Config resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def put_aggregation_authorization(
        self,
        x_amz_target: XAmzTargetPutAggregationAuthorizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutAggregationAuthorizationErrorBody]:
        """Authorizes the aggregator account and region to collect data from the source account and region. Tags are
        added at creation and cannot be updated with this operation PutAggregationAuthorization is an idempotent API.
        Subsequent requests won’t create a duplicate resource if one was already created. If a following request has
        different tags values, Config will ignore these differences and treat it as an idempotent request of the
        previous. In this case, tags will not be updated, even if they are different. Use TagResource and UntagResource
        to update tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutAggregationAuthorization"),
            headers=[
                param[XAmzTargetPutAggregationAuthorizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_aggregation_authorization_error_mapper,
            request_options=request_options,
        )

    async def put_config_rule(
        self, x_amz_target: XAmzTargetPutConfigRuleOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutConfigRuleErrorBody]:
        """Adds or updates an Config rule to evaluate if your Amazon Web Services resources comply with your desired
        configurations. For information on how many Config rules you can have per account, see Service Limits in the
        Config Developer Guide. There are two types of rules: Config Managed Rules and Config Custom Rules. You can use
        PutConfigRule to create both Config Managed Rules and Config Custom Rules. Config Managed Rules are predefined,
        customizable rules created by Config. For a list of managed rules, see List of Config Managed Rules. If you are
        adding an Config managed rule, you must specify the rule's identifier for the SourceIdentifier key. Config
        Custom Rules are rules that you create from scratch. There are two ways to create Config custom rules: with
        Lambda functions ( Lambda Developer Guide) and with Guard (Guard GitHub Repository), a policy-as-code language.
        Config custom rules created with Lambda are called Config Custom Lambda Rules and Config custom rules created
        with Guard are called Config Custom Policy Rules. If you are adding a new Config Custom Lambda rule, you first
        need to create an Lambda function that the rule invokes to evaluate your resources. When you use PutC

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConfigRule"),
            headers=[
                param[XAmzTargetPutConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_config_rule_error_mapper,
            request_options=request_options,
        )

    async def put_configuration_aggregator(
        self,
        x_amz_target: XAmzTargetPutConfigurationAggregatorOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutConfigurationAggregatorErrorBody]:
        """Creates and updates the configuration aggregator with the selected source accounts and regions. The source
        account can be individual account(s) or an organization. accountIds that are passed will be replaced with
        existing accounts. If you want to add additional accounts into the aggregator, call
        DescribeConfigurationAggregators to get the previous accounts and then append new ones. Config should be enabled
        in source accounts and regions you want to aggregate. If your source type is an organization, you must be signed
        in to the management account or a registered delegated administrator and all the features must be enabled in
        your organization. If the caller is a management account, Config calls EnableAwsServiceAccess API to enable
        integration between Config and Organizations. If the caller is a registered delegated administrator, Config
        calls ListDelegatedAdministrators API to verify whether the caller is a valid delegated administrator. To
        register a delegated administrator, see Register a Delegated Administrator in the Config developer guide. Tags
        are added at creation and cannot be updated with this operation PutConfigurationAggregator is an idempotent API.
        Subsequent requests wo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConfigurationAggregator"),
            headers=[
                param[XAmzTargetPutConfigurationAggregatorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_configuration_aggregator_error_mapper,
            request_options=request_options,
        )

    async def put_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutConfigurationRecorderErrorBody]:
        """Creates or updates the customer managed configuration recorder. You can use this operation to create a new
        customer managed configuration recorder or to update the roleARN and the recordingGroup for an existing customer
        managed configuration recorder. To start the customer managed configuration recorder and begin recording
        configuration changes for the resource types you specify, use the StartConfigurationRecorder operation. For more
        information, see Working with the Configuration Recorder in the Config Developer Guide. One customer managed
        configuration recorder per account per Region You can create only one customer managed configuration recorder
        for each account for each Amazon Web Services Region. Default is to record all supported resource types,
        excluding the global IAM resource types If you have not specified values for the recordingGroup field, the
        default for the customer managed configuration recorder is to record all supported resource types, excluding the
        global IAM resource types: AWS::IAM::Group, AWS::IAM::Policy, AWS::IAM::Role, and AWS::IAM::User. Tags are added
        at creation and cannot be updated PutConfigurationRecorder is an idempotent API. Subsequent requests won’

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConfigurationRecorder"),
            headers=[
                param[XAmzTargetPutConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    async def put_conformance_pack(
        self,
        x_amz_target: XAmzTargetPutConformancePackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutConformancePackErrorBody]:
        """Creates or updates a conformance pack. A conformance pack is a collection of Config rules that can be easily
        deployed in an account and a region and across an organization. For information on how many conformance packs
        you can have per account, see Service Limits in the Config Developer Guide. When you use PutConformancePack to
        deploy conformance packs in your account, the operation can create Config rules and remediation actions without
        requiring config:PutConfigRule or config:PutRemediationConfigurations permissions in your account IAM policies.
        This API uses the AWSServiceRoleForConfigConforms service-linked role in your account to create conformance pack
        resources. This service-linked role includes the permissions to create Config rules and remediation
        configurations, even if your account IAM policies explicitly deny these actions. This API creates a
        service-linked role AWSServiceRoleForConfigConforms in your account. The service-linked role is created only
        when the role does not exist in your account. You must specify only one of the follow parameters: TemplateS3Uri,
        TemplateBody or TemplateSSMDocumentDetails. Tags are added at creation and cannot be updated with this operatio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConformancePack"),
            headers=[
                param[XAmzTargetPutConformancePackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_conformance_pack_error_mapper,
            request_options=request_options,
        )

    async def put_delivery_channel(
        self,
        x_amz_target: XAmzTargetPutDeliveryChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutDeliveryChannelErrorBody]:
        """Creates or updates a delivery channel to deliver configuration information and other compliance information.
        You can use this operation to create a new delivery channel or to update the Amazon S3 bucket and the Amazon SNS
        topic of an existing delivery channel. For more information, see Working with the Delivery Channel in the Config
        Developer Guide. One delivery channel per account per Region You can have only one delivery channel for each
        account for each Amazon Web Services Region.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutDeliveryChannel"),
            headers=[
                param[XAmzTargetPutDeliveryChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_delivery_channel_error_mapper,
            request_options=request_options,
        )

    async def put_evaluations(
        self, x_amz_target: XAmzTargetPutEvaluationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutEvaluationsErrorBody]:
        """Used by an Lambda function to deliver evaluation results to Config. This operation is required in every
        Lambda function that is invoked by an Config rule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutEvaluations"),
            headers=[
                param[XAmzTargetPutEvaluationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_evaluations_error_mapper,
            request_options=request_options,
        )

    async def put_external_evaluation(
        self,
        x_amz_target: XAmzTargetPutExternalEvaluationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutExternalEvaluationErrorBody]:
        """Add or updates the evaluations for process checks. This API checks if the rule is a process check when the
        name of the Config rule is provided.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutExternalEvaluation"),
            headers=[
                param[XAmzTargetPutExternalEvaluationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_external_evaluation_error_mapper,
            request_options=request_options,
        )

    async def put_organization_config_rule(
        self,
        x_amz_target: XAmzTargetPutOrganizationConfigRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutOrganizationConfigRuleErrorBody]:
        """Adds or updates an Config rule for your entire organization to evaluate if your Amazon Web Services resources
        comply with your desired configurations. For information on how many organization Config rules you can have per
        account, see Service Limits in the Config Developer Guide. Only a management account and a delegated
        administrator can create or update an organization Config rule. When calling this API with a delegated
        administrator, you must ensure Organizations ListDelegatedAdministrator permissions are added. An organization
        can have up to 3 delegated administrators. This API enables organization service access through the
        EnableAWSServiceAccess action and creates a service-linked role AWSServiceRoleForConfigMultiAccountSetup in the
        management or delegated administrator account of your organization. The service-linked role is created only when
        the role does not exist in the caller account. Config verifies the existence of role with GetRole action. To use
        this API with delegated administrator, register a delegated administrator by calling Amazon Web Services
        Organization register-delegated-administrator for config-multiaccountsetup.amazonaws.com. There are two types of
        rules:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutOrganizationConfigRule"),
            headers=[
                param[XAmzTargetPutOrganizationConfigRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_organization_config_rule_error_mapper,
            request_options=request_options,
        )

    async def put_organization_conformance_pack(
        self,
        x_amz_target: XAmzTargetPutOrganizationConformancePackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutOrganizationConformancePackErrorBody]:
        """Deploys conformance packs across member accounts in an Amazon Web Services Organization. For information on
        how many organization conformance packs and how many Config rules you can have per account, see Service Limits
        in the Config Developer Guide. Only a management account and a delegated administrator can call this API. When
        calling this API with a delegated administrator, you must ensure Organizations ListDelegatedAdministrator
        permissions are added. An organization can have up to 3 delegated administrators. When you use
        PutOrganizationConformancePack to deploy conformance packs across member accounts, the operation can create
        Config rules and remediation actions without requiring config:PutConfigRule or
        config:PutRemediationConfigurations permissions in member account IAM policies. This API uses the
        AWSServiceRoleForConfigConforms service-linked role in each member account to create conformance pack resources.
        This service-linked role includes the permissions to create Config rules and remediation configurations, even if
        member account IAM policies explicitly deny these actions. This API enables organization service access for
        config-multiaccountsetup.amazonaws.com through the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutOrganizationConformancePack"),
            headers=[
                param[XAmzTargetPutOrganizationConformancePackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_organization_conformance_pack_error_mapper,
            request_options=request_options,
        )

    async def put_remediation_configurations(
        self,
        x_amz_target: XAmzTargetPutRemediationConfigurationsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRemediationConfigurationsErrorBody]:
        """Adds or updates the remediation configuration with a specific Config rule with the selected target or action.
        The API creates the RemediationConfiguration object for the Config rule. The Config rule must already exist for
        you to add a remediation configuration. The target (SSM document) must exist and have permissions to use the
        target. Be aware of backward incompatible changes If you make backward incompatible changes to the SSM document,
        you must call this again to ensure the remediations can run. This API does not support adding remediation
        configurations for service-linked Config Rules such as Organization Config rules, the rules deployed by
        conformance packs, and rules deployed by Amazon Web Services Security Hub. Required fields For manual
        remediation configuration, you need to provide a value for automationAssumeRole or use a value in the
        assumeRolefield to remediate your resources. The SSM automation document can use either as long as it maps to a
        valid parameter. However, for automatic remediation configuration, the only valid assumeRole field value is
        AutomationAssumeRole and you need to provide a value for AutomationAssumeRole to remediate your resources. Auto
        remediatio

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRemediationConfigurations"),
            headers=[
                param[XAmzTargetPutRemediationConfigurationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_remediation_configurations_error_mapper,
            request_options=request_options,
        )

    async def put_remediation_exceptions(
        self,
        x_amz_target: XAmzTargetPutRemediationExceptionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRemediationExceptionsErrorBody]:
        """A remediation exception is when a specified resource is no longer considered for auto-remediation. This API
        adds a new exception or updates an existing exception for a specified resource with a specified Config rule.
        Exceptions block auto remediation Config generates a remediation exception when a problem occurs running a
        remediation action for a specified resource. Remediation exceptions blocks auto-remediation until the exception
        is cleared. Manual remediation is recommended when placing an exception When placing an exception on an Amazon
        Web Services resource, it is recommended that remediation is set as manual remediation until the given Config
        rule for the specified resource evaluates the resource as NON_COMPLIANT. Once the resource has been evaluated as
        NON_COMPLIANT, you can add remediation exceptions and change the remediation type back from Manual to Auto if
        you want to use auto-remediation. Otherwise, using auto-remediation before a NON_COMPLIANT evaluation result can
        delete resources before the exception is applied. Exceptions can only be performed on non-compliant resources
        Placing an exception can only be performed on resources that are NON_COMPLIANT. If you use this A

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRemediationExceptions"),
            headers=[
                param[XAmzTargetPutRemediationExceptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_remediation_exceptions_error_mapper,
            request_options=request_options,
        )

    async def put_resource_config(
        self,
        x_amz_target: XAmzTargetPutResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutResourceConfigErrorBody]:
        """Records the configuration state for the resource provided in the request. The configuration state of a
        resource is represented in Config as Configuration Items. Once this API records the configuration item, you can
        retrieve the list of configuration items for the custom resource type using existing Config APIs. The custom
        resource type must be registered with CloudFormation. This API accepts the configuration item registered with
        CloudFormation. When you call this API, Config only stores configuration state of the resource provided in the
        request. This API does not change or remediate the configuration of the resource. Write-only schema properites
        are not recorded as part of the published configuration item.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutResourceConfig"),
            headers=[
                param[XAmzTargetPutResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_resource_config_error_mapper,
            request_options=request_options,
        )

    async def put_retention_configuration(
        self,
        x_amz_target: XAmzTargetPutRetentionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRetentionConfigurationErrorBody]:
        """Creates and updates the retention configuration with details about retention period (number of days) that
        Config stores your historical information. The API creates the RetentionConfiguration object and names the
        object as default. When you have a RetentionConfiguration object named default, calling the API modifies the
        default object. Currently, Config supports only one retention configuration per region in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRetentionConfiguration"),
            headers=[
                param[XAmzTargetPutRetentionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_retention_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_stored_query(
        self, x_amz_target: XAmzTargetPutStoredQueryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutStoredQueryErrorBody]:
        """Saves a new query or updates an existing saved query. The QueryName must be unique for a single Amazon Web
        Services account and a single Amazon Web Services Region. You can create upto 300 queries in a single Amazon Web
        Services account and a single Amazon Web Services Region. Tags are added at creation and cannot be updated
        PutStoredQuery is an idempotent API. Subsequent requests won’t create a duplicate resource if one was already
        created. If a following request has different tags values, Config will ignore these differences and treat it as
        an idempotent request of the previous. In this case, tags will not be updated, even if they are different.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutStoredQuery"),
            headers=[
                param[XAmzTargetPutStoredQueryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_stored_query_error_mapper,
            request_options=request_options,
        )

    async def select_aggregate_resource_config(
        self,
        x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SelectAggregateResourceConfigErrorBody]:
        """Accepts a structured query language (SQL) SELECT command and an aggregator to query configuration state of
        Amazon Web Services resources across multiple accounts and regions, performs the corresponding search, and
        returns resource configurations matching the properties. For more information about query components, see the
        Query Components section in the Config Developer Guide. If you run an aggregation query (i.e., using GROUP BY or
        using aggregate functions such as COUNT; e.g., SELECT resourceId, COUNT(*) WHERE resourceType = 'AWS::IAM::Role'
        GROUP BY resourceId) and do not specify the MaxResults or the Limit query parameters, the default page size is
        set to 500. If you run a non-aggregation query (i.e., not using GROUP BY or aggregate function; e.g., SELECT *
        WHERE resourceType = 'AWS::IAM::Role') and do not specify the MaxResults or the Limit query parameters, the
        default page size is set to 25.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SelectAggregateResourceConfig"),
            headers=[
                param[XAmzTargetSelectAggregateResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=select_aggregate_resource_config_error_mapper,
            request_options=request_options,
        )

    async def select_resource_config(
        self,
        x_amz_target: XAmzTargetSelectResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SelectResourceConfigErrorBody]:
        """Accepts a structured query language (SQL) SELECT command, performs the corresponding search, and returns
        resource configurations matching the properties. For more information about query components, see the Query
        Components section in the Config Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SelectResourceConfig"),
            headers=[
                param[XAmzTargetSelectResourceConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=select_resource_config_error_mapper,
            request_options=request_options,
        )

    async def start_config_rules_evaluation(
        self,
        x_amz_target: XAmzTargetStartConfigRulesEvaluationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartConfigRulesEvaluationErrorBody]:
        """Runs an on-demand evaluation for the specified Config rules against the last known configuration state of the
        resources. Use StartConfigRulesEvaluation when you want to test that a rule you updated is working as expected.
        StartConfigRulesEvaluation does not re-record the latest configuration state for your resources. It re-runs an
        evaluation against the last known state of your resources. You can specify up to 25 Config rules per request. An
        existing StartConfigRulesEvaluation call for the specified rules must complete before you can call the API
        again. If you chose to have Config stream to an Amazon SNS topic, you will receive a ConfigRuleEvaluationStarted
        notification when the evaluation starts. You don't need to call the StartConfigRulesEvaluation API to run an
        evaluation for a new rule. When you create a rule, Config evaluates your resources against the rule
        automatically. The StartConfigRulesEvaluation API is useful if you want to run on-demand evaluations, such as
        the following example: You have a custom rule that evaluates your IAM resources every 24 hours. You update your
        Lambda function to add additional conditions to your rule. Instead of waiting for the next periodic eva

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartConfigRulesEvaluation"),
            headers=[
                param[XAmzTargetStartConfigRulesEvaluationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_config_rules_evaluation_error_mapper,
            request_options=request_options,
        )

    async def start_configuration_recorder(
        self,
        x_amz_target: XAmzTargetStartConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartConfigurationRecorderErrorBody]:
        """Starts the customer managed configuration recorder. The customer managed configuration recorder will begin
        recording configuration changes for the resource types you specify. You must have created a delivery channel to
        successfully start the customer managed configuration recorder. You can use the PutDeliveryChannel operation to
        create a delivery channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartConfigurationRecorder"),
            headers=[
                param[XAmzTargetStartConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    async def start_remediation_execution(
        self,
        x_amz_target: XAmzTargetStartRemediationExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartRemediationExecutionErrorBody]:
        """Runs an on-demand remediation for the specified Config rules against the last known remediation
        configuration. It runs an execution against the current state of your resources. Remediation execution is
        asynchronous. You can specify up to 100 resource keys per request. An existing StartRemediationExecution call
        for the specified resource keys must complete before you can call the API again.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartRemediationExecution"),
            headers=[
                param[XAmzTargetStartRemediationExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_remediation_execution_error_mapper,
            request_options=request_options,
        )

    async def start_resource_evaluation(
        self,
        x_amz_target: XAmzTargetStartResourceEvaluationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartResourceEvaluationErrorBody]:
        """Runs an on-demand evaluation for the specified resource to determine whether the resource details will comply
        with configured Config rules. You can also use it for evaluation purposes. Config recommends using an evaluation
        context. It runs an execution against the resource details with all of the Config rules in your account that
        match with the specified proactive mode and resource type. Ensure you have the cloudformation:DescribeType role
        setup to validate the resource type schema. You can find the Resource type schema in "Amazon Web Services public
        extensions" within the CloudFormation registry or with the following CLI commmand: aws cloudformation
        describe-type --type-name "AWS::S3::Bucket" --type RESOURCE. For more information, see Managing extensions
        through the CloudFormation registry and Amazon Web Services resource and property types reference in the
        CloudFormation User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartResourceEvaluation"),
            headers=[
                param[XAmzTargetStartResourceEvaluationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_resource_evaluation_error_mapper,
            request_options=request_options,
        )

    async def stop_configuration_recorder(
        self,
        x_amz_target: XAmzTargetStopConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopConfigurationRecorderErrorBody]:
        """Stops the customer managed configuration recorder. The customer managed configuration recorder will stop
        recording configuration changes for the resource types you have specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopConfigurationRecorder"),
            headers=[
                param[XAmzTargetStopConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates the specified tags to a resource with the specified ResourceArn. If existing tags on a resource
        are not specified in the request parameters, they are not changed. If existing tags are specified, however, then
        their values will be updated. When a resource is deleted, the tags associated with that resource are deleted as
        well.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Deletes specified tags from a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
