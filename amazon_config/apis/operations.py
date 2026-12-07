from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.associate_resource_types_error import (
    AssociateResourceTypesErrorBody,
    associate_resource_types_error_mapper,
)
from ..errors.delete_service_linked_configuration_recorder_error import (
    DeleteServiceLinkedConfigurationRecorderErrorBody,
    delete_service_linked_configuration_recorder_error_mapper,
)
from ..errors.deliver_config_snapshot2_error import (
    DeliverConfigSnapshot2ErrorBody,
    deliver_config_snapshot2_error_mapper,
)
from ..errors.disassociate_resource_types_error import (
    DisassociateResourceTypesErrorBody,
    disassociate_resource_types_error_mapper,
)
from ..errors.list_configuration_recorders_error import (
    ListConfigurationRecordersErrorBody,
    list_configuration_recorders_error_mapper,
)
from ..errors.put_service_linked_configuration_recorder_error import (
    PutServiceLinkedConfigurationRecorderErrorBody,
    put_service_linked_configuration_recorder_error_mapper,
)
from ..errors.put_third_party_service_linked_configuration_recorder_error import (
    PutThirdPartyServiceLinkedConfigurationRecorderErrorBody,
    put_third_party_service_linked_configuration_recorder_error_mapper,
)
from ..errors.select_aggregate_resource_config2_error import (
    SelectAggregateResourceConfig2ErrorBody,
    select_aggregate_resource_config2_error_mapper,
)
from ..errors.select_resource_config2_error import SelectResourceConfig2ErrorBody, select_resource_config2_error_mapper
from ..models.enums.x_amz_target_associate_resource_types import XAmzTargetAssociateResourceTypesOrStr
from ..models.enums.x_amz_target_delete_service_linked_configuration_recorder import (
    XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr,
)
from ..models.enums.x_amz_target_deliver_config_snapshot import XAmzTargetDeliverConfigSnapshotOrStr
from ..models.enums.x_amz_target_disassociate_resource_types import XAmzTargetDisassociateResourceTypesOrStr
from ..models.enums.x_amz_target_list_configuration_recorders import XAmzTargetListConfigurationRecordersOrStr
from ..models.enums.x_amz_target_put_service_linked_configuration_recorder import (
    XAmzTargetPutServiceLinkedConfigurationRecorderOrStr,
)
from ..models.enums.x_amz_target_put_third_party_service_linked_configuration_recorder import (
    XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr,
)
from ..models.enums.x_amz_target_select_aggregate_resource_config import XAmzTargetSelectAggregateResourceConfigOrStr
from ..models.enums.x_amz_target_select_resource_config import XAmzTargetSelectResourceConfigOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def associate_resource_types(
        self,
        x_amz_target: XAmzTargetAssociateResourceTypesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds all resource types specified in the ResourceTypes list to the RecordingGroup of specified configuration
        recorder and includes those resource types when recording. For this operation, the specified configuration
        recorder must use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; NoSuchConfigurationRecorderException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.associate_resource_types(x_amz_target, request_options=request_options))

    def delete_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing service-linked configuration recorder. This operation does not delete the configuration
        information that was previously recorded. You will be able to access the previously recorded information by
        using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config
        console until you have created a new service-linked configuration recorder for the same service. The recording
        scope determines if you receive configuration items The recording scope is set by the service that is linked to
        the configuration recorder and determines whether you receive configuration items (CIs) in the delivery channel.
        If the recording scope is internal, you will not receive CIs in the delivery channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; NoSuchConfigurationRecorderException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_service_linked_configuration_recorder(
                x_amz_target, request_options=request_options
            ),
        )

    def deliver_config_snapshot2(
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
        return unwrap(self._with_raw_response.deliver_config_snapshot2(x_amz_target, request_options=request_options))

    def disassociate_resource_types(
        self,
        x_amz_target: XAmzTargetDisassociateResourceTypesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes all resource types specified in the ResourceTypes list from the RecordingGroup of configuration
        recorder and excludes these resource types when recording. For this operation, the configuration recorder must
        use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; NoSuchConfigurationRecorderException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_resource_types(x_amz_target, request_options=request_options)
        )

    def list_configuration_recorders(
        self,
        x_amz_target: XAmzTargetListConfigurationRecordersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of configuration recorders depending on the filters you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_configuration_recorders(x_amz_target, request_options=request_options)
        )

    def put_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a service-linked configuration recorder that is linked to a specific Amazon Web Services service
        based on the ServicePrincipal you specify. The configuration recorder's name, recordingGroup, recordingMode, and
        recordingScope is set by the service that is linked to the configuration recorder. For more information and a
        list of supported services/service principals, see Working with the Configuration Recorder in the Config
        Developer Guide. This API creates a service-linked role AWSServiceRoleForConfig in your account. The
        service-linked role is created only when the role does not exist in your account. The recording scope determines
        if you receive configuration items The recording scope is set by the service that is linked to the configuration
        recorder and determines whether you receive configuration items (CIs) in the delivery channel. If the recording
        scope is internal, you will not receive CIs in the delivery channel. Tags are added at creation and cannot be
        updated with this operation Use TagResource and UntagResource to update tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InsufficientPermissionsException; LimitExceededException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_service_linked_configuration_recorder(
                x_amz_target, request_options=request_options
            ),
        )

    def put_third_party_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a service-linked configuration recorder that is linked to a third-party cloud service
        provider based on the ConnectorArn you specify. The configuration recorder's name, recordingGroup,
        recordingMode, and recordingScope is set by the service that is linked to the configuration recorder. If a
        service-linked configuration recorder already exists for the specified service principal and connector, calling
        this operation again updates the ScopeConfiguration. This operation can only be called by the Amazon Web
        Services service linked to the configuration recorder Customers cannot call this operation directly. Only the
        linked Amazon Web Services service can create or update the service-linked configuration recorder. Tags are
        added at creation and cannot be updated with this operation Use TagResource and UntagResource to update tags
        after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InsufficientPermissionsException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.put_third_party_service_linked_configuration_recorder(
                x_amz_target, request_options=request_options
            ),
        )

    def select_aggregate_resource_config2(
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
            self._with_raw_response.select_aggregate_resource_config2(x_amz_target, request_options=request_options)
        )

    def select_resource_config2(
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
        return unwrap(self._with_raw_response.select_resource_config2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def associate_resource_types(
        self,
        x_amz_target: XAmzTargetAssociateResourceTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds all resource types specified in the ResourceTypes list to the RecordingGroup of specified configuration
        recorder and includes those resource types when recording. For this operation, the specified configuration
        recorder must use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; NoSuchConfigurationRecorderException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_resource_types(x_amz_target, request_options=request_options)
        )

    async def delete_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing service-linked configuration recorder. This operation does not delete the configuration
        information that was previously recorded. You will be able to access the previously recorded information by
        using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config
        console until you have created a new service-linked configuration recorder for the same service. The recording
        scope determines if you receive configuration items The recording scope is set by the service that is linked to
        the configuration recorder and determines whether you receive configuration items (CIs) in the delivery channel.
        If the recording scope is internal, you will not receive CIs in the delivery channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; NoSuchConfigurationRecorderException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_service_linked_configuration_recorder(
                x_amz_target, request_options=request_options
            ),
        )

    async def deliver_config_snapshot2(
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
            await self._with_raw_response.deliver_config_snapshot2(x_amz_target, request_options=request_options)
        )

    async def disassociate_resource_types(
        self,
        x_amz_target: XAmzTargetDisassociateResourceTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes all resource types specified in the ResourceTypes list from the RecordingGroup of configuration
        recorder and excludes these resource types when recording. For this operation, the configuration recorder must
        use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; NoSuchConfigurationRecorderException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_resource_types(x_amz_target, request_options=request_options)
        )

    async def list_configuration_recorders(
        self,
        x_amz_target: XAmzTargetListConfigurationRecordersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of configuration recorders depending on the filters you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_configuration_recorders(x_amz_target, request_options=request_options)
        )

    async def put_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a service-linked configuration recorder that is linked to a specific Amazon Web Services service
        based on the ServicePrincipal you specify. The configuration recorder's name, recordingGroup, recordingMode, and
        recordingScope is set by the service that is linked to the configuration recorder. For more information and a
        list of supported services/service principals, see Working with the Configuration Recorder in the Config
        Developer Guide. This API creates a service-linked role AWSServiceRoleForConfig in your account. The
        service-linked role is created only when the role does not exist in your account. The recording scope determines
        if you receive configuration items The recording scope is set by the service that is linked to the configuration
        recorder and determines whether you receive configuration items (CIs) in the delivery channel. If the recording
        scope is internal, you will not receive CIs in the delivery channel. Tags are added at creation and cannot be
        updated with this operation Use TagResource and UntagResource to update tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InsufficientPermissionsException; LimitExceededException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_service_linked_configuration_recorder(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_third_party_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates a service-linked configuration recorder that is linked to a third-party cloud service
        provider based on the ConnectorArn you specify. The configuration recorder's name, recordingGroup,
        recordingMode, and recordingScope is set by the service that is linked to the configuration recorder. If a
        service-linked configuration recorder already exists for the specified service principal and connector, calling
        this operation again updates the ScopeConfiguration. This operation can only be called by the Amazon Web
        Services service linked to the configuration recorder Customers cannot call this operation directly. Only the
        linked Amazon Web Services service can create or update the service-linked configuration recorder. Tags are
        added at creation and cannot be updated with this operation Use TagResource and UntagResource to update tags
        after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InsufficientPermissionsException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_third_party_service_linked_configuration_recorder(
                x_amz_target, request_options=request_options
            ),
        )

    async def select_aggregate_resource_config2(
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
            await self._with_raw_response.select_aggregate_resource_config2(
                x_amz_target, request_options=request_options
            ),
        )

    async def select_resource_config2(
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
            await self._with_raw_response.select_resource_config2(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_resource_types(
        self,
        x_amz_target: XAmzTargetAssociateResourceTypesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateResourceTypesErrorBody]:
        """Adds all resource types specified in the ResourceTypes list to the RecordingGroup of specified configuration
        recorder and includes those resource types when recording. For this operation, the specified configuration
        recorder must use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateResourceTypes"),
            headers=[
                param[XAmzTargetAssociateResourceTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_resource_types_error_mapper,
            request_options=request_options,
        )

    def delete_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServiceLinkedConfigurationRecorderErrorBody]:
        """Deletes an existing service-linked configuration recorder. This operation does not delete the configuration
        information that was previously recorded. You will be able to access the previously recorded information by
        using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config
        console until you have created a new service-linked configuration recorder for the same service. The recording
        scope determines if you receive configuration items The recording scope is set by the service that is linked to
        the configuration recorder and determines whether you receive configuration items (CIs) in the delivery channel.
        If the recording scope is internal, you will not receive CIs in the delivery channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteServiceLinkedConfigurationRecorder"),
            headers=[
                param[XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_service_linked_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    def deliver_config_snapshot2(
        self, x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeliverConfigSnapshot2ErrorBody]:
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
            error_mapper=deliver_config_snapshot2_error_mapper,
            request_options=request_options,
        )

    def disassociate_resource_types(
        self,
        x_amz_target: XAmzTargetDisassociateResourceTypesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateResourceTypesErrorBody]:
        """Removes all resource types specified in the ResourceTypes list from the RecordingGroup of configuration
        recorder and excludes these resource types when recording. For this operation, the configuration recorder must
        use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateResourceTypes"),
            headers=[
                param[XAmzTargetDisassociateResourceTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_resource_types_error_mapper,
            request_options=request_options,
        )

    def list_configuration_recorders(
        self,
        x_amz_target: XAmzTargetListConfigurationRecordersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListConfigurationRecordersErrorBody]:
        """Returns a list of configuration recorders depending on the filters you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListConfigurationRecorders"),
            headers=[
                param[XAmzTargetListConfigurationRecordersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_configuration_recorders_error_mapper,
            request_options=request_options,
        )

    def put_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutServiceLinkedConfigurationRecorderErrorBody]:
        """Creates a service-linked configuration recorder that is linked to a specific Amazon Web Services service
        based on the ServicePrincipal you specify. The configuration recorder's name, recordingGroup, recordingMode, and
        recordingScope is set by the service that is linked to the configuration recorder. For more information and a
        list of supported services/service principals, see Working with the Configuration Recorder in the Config
        Developer Guide. This API creates a service-linked role AWSServiceRoleForConfig in your account. The
        service-linked role is created only when the role does not exist in your account. The recording scope determines
        if you receive configuration items The recording scope is set by the service that is linked to the configuration
        recorder and determines whether you receive configuration items (CIs) in the delivery channel. If the recording
        scope is internal, you will not receive CIs in the delivery channel. Tags are added at creation and cannot be
        updated with this operation Use TagResource and UntagResource to update tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutServiceLinkedConfigurationRecorder"),
            headers=[
                param[XAmzTargetPutServiceLinkedConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_service_linked_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    def put_third_party_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutThirdPartyServiceLinkedConfigurationRecorderErrorBody]:
        """Creates or updates a service-linked configuration recorder that is linked to a third-party cloud service
        provider based on the ConnectorArn you specify. The configuration recorder's name, recordingGroup,
        recordingMode, and recordingScope is set by the service that is linked to the configuration recorder. If a
        service-linked configuration recorder already exists for the specified service principal and connector, calling
        this operation again updates the ScopeConfiguration. This operation can only be called by the Amazon Web
        Services service linked to the configuration recorder Customers cannot call this operation directly. Only the
        linked Amazon Web Services service can create or update the service-linked configuration recorder. Tags are
        added at creation and cannot be updated with this operation Use TagResource and UntagResource to update tags
        after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutThirdPartyServiceLinkedConfigurationRecorder"),
            headers=[
                param[XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_third_party_service_linked_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    def select_aggregate_resource_config2(
        self,
        x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SelectAggregateResourceConfig2ErrorBody]:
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
            error_mapper=select_aggregate_resource_config2_error_mapper,
            request_options=request_options,
        )

    def select_resource_config2(
        self, x_amz_target: XAmzTargetSelectResourceConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SelectResourceConfig2ErrorBody]:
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
            error_mapper=select_resource_config2_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_resource_types(
        self,
        x_amz_target: XAmzTargetAssociateResourceTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateResourceTypesErrorBody]:
        """Adds all resource types specified in the ResourceTypes list to the RecordingGroup of specified configuration
        recorder and includes those resource types when recording. For this operation, the specified configuration
        recorder must use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateResourceTypes"),
            headers=[
                param[XAmzTargetAssociateResourceTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_resource_types_error_mapper,
            request_options=request_options,
        )

    async def delete_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteServiceLinkedConfigurationRecorderErrorBody]:
        """Deletes an existing service-linked configuration recorder. This operation does not delete the configuration
        information that was previously recorded. You will be able to access the previously recorded information by
        using the GetResourceConfigHistory operation, but you will not be able to access this information in the Config
        console until you have created a new service-linked configuration recorder for the same service. The recording
        scope determines if you receive configuration items The recording scope is set by the service that is linked to
        the configuration recorder and determines whether you receive configuration items (CIs) in the delivery channel.
        If the recording scope is internal, you will not receive CIs in the delivery channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteServiceLinkedConfigurationRecorder"),
            headers=[
                param[XAmzTargetDeleteServiceLinkedConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_service_linked_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    async def deliver_config_snapshot2(
        self,
        x_amz_target: XAmzTargetDeliverConfigSnapshotOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeliverConfigSnapshot2ErrorBody]:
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
            error_mapper=deliver_config_snapshot2_error_mapper,
            request_options=request_options,
        )

    async def disassociate_resource_types(
        self,
        x_amz_target: XAmzTargetDisassociateResourceTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateResourceTypesErrorBody]:
        """Removes all resource types specified in the ResourceTypes list from the RecordingGroup of configuration
        recorder and excludes these resource types when recording. For this operation, the configuration recorder must
        use a RecordingStrategy that is either INCLUSION_BY_RESOURCE_TYPES or EXCLUSION_BY_RESOURCE_TYPES.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateResourceTypes"),
            headers=[
                param[XAmzTargetDisassociateResourceTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_resource_types_error_mapper,
            request_options=request_options,
        )

    async def list_configuration_recorders(
        self,
        x_amz_target: XAmzTargetListConfigurationRecordersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListConfigurationRecordersErrorBody]:
        """Returns a list of configuration recorders depending on the filters you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListConfigurationRecorders"),
            headers=[
                param[XAmzTargetListConfigurationRecordersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_configuration_recorders_error_mapper,
            request_options=request_options,
        )

    async def put_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutServiceLinkedConfigurationRecorderErrorBody]:
        """Creates a service-linked configuration recorder that is linked to a specific Amazon Web Services service
        based on the ServicePrincipal you specify. The configuration recorder's name, recordingGroup, recordingMode, and
        recordingScope is set by the service that is linked to the configuration recorder. For more information and a
        list of supported services/service principals, see Working with the Configuration Recorder in the Config
        Developer Guide. This API creates a service-linked role AWSServiceRoleForConfig in your account. The
        service-linked role is created only when the role does not exist in your account. The recording scope determines
        if you receive configuration items The recording scope is set by the service that is linked to the configuration
        recorder and determines whether you receive configuration items (CIs) in the delivery channel. If the recording
        scope is internal, you will not receive CIs in the delivery channel. Tags are added at creation and cannot be
        updated with this operation Use TagResource and UntagResource to update tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutServiceLinkedConfigurationRecorder"),
            headers=[
                param[XAmzTargetPutServiceLinkedConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_service_linked_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    async def put_third_party_service_linked_configuration_recorder(
        self,
        x_amz_target: XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutThirdPartyServiceLinkedConfigurationRecorderErrorBody]:
        """Creates or updates a service-linked configuration recorder that is linked to a third-party cloud service
        provider based on the ConnectorArn you specify. The configuration recorder's name, recordingGroup,
        recordingMode, and recordingScope is set by the service that is linked to the configuration recorder. If a
        service-linked configuration recorder already exists for the specified service principal and connector, calling
        this operation again updates the ScopeConfiguration. This operation can only be called by the Amazon Web
        Services service linked to the configuration recorder Customers cannot call this operation directly. Only the
        linked Amazon Web Services service can create or update the service-linked configuration recorder. Tags are
        added at creation and cannot be updated with this operation Use TagResource and UntagResource to update tags
        after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutThirdPartyServiceLinkedConfigurationRecorder"),
            headers=[
                param[XAmzTargetPutThirdPartyServiceLinkedConfigurationRecorderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_third_party_service_linked_configuration_recorder_error_mapper,
            request_options=request_options,
        )

    async def select_aggregate_resource_config2(
        self,
        x_amz_target: XAmzTargetSelectAggregateResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SelectAggregateResourceConfig2ErrorBody]:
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
            error_mapper=select_aggregate_resource_config2_error_mapper,
            request_options=request_options,
        )

    async def select_resource_config2(
        self,
        x_amz_target: XAmzTargetSelectResourceConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SelectResourceConfig2ErrorBody]:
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
            error_mapper=select_resource_config2_error_mapper,
            request_options=request_options,
        )
