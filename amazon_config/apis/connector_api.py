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
from ..errors.delete_connector_error import DeleteConnectorErrorBody, delete_connector_error_mapper
from ..errors.get_connector_error import GetConnectorErrorBody, get_connector_error_mapper
from ..errors.list_connectors_error import ListConnectorsErrorBody, list_connectors_error_mapper
from ..errors.put_connector_error import PutConnectorErrorBody, put_connector_error_mapper
from ..models.enums.x_amz_target_aws_config_connector_api import XAmzTargetAwsConfigConnectorApiOrStr
from ..models.enums.x_amz_target_get_connector import XAmzTargetGetConnectorOrStr
from ..models.enums.x_amz_target_list_connectors import XAmzTargetListConnectorsOrStr
from ..models.enums.x_amz_target_put_connector import XAmzTargetPutConnectorOrStr
from ..server.server import Server


class ConnectorApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ConnectorApiWithRawResponse(client, server, auth)

    def delete_connector(
        self, x_amz_target: XAmzTargetAwsConfigConnectorApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_connector(x_amz_target, request_options=request_options))

    def get_connector(
        self, x_amz_target: XAmzTargetGetConnectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the details of the specified connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_connector(x_amz_target, request_options=request_options))

    def list_connectors(
        self, x_amz_target: XAmzTargetListConnectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of connectors depending on the filters you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_connectors(x_amz_target, request_options=request_options))

    def put_connector(
        self, x_amz_target: XAmzTargetPutConnectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a connector that specifies the connection between a third-party cloud service provider and Config. A
        connector is required to create a service-linked configuration recorder for a third-party cloud service provider
        using the PutThirdPartyServiceLinkedConfigurationRecorder operation. This API creates a service-linked role
        AWSServiceRoleForConfigThirdParty in your account. The service-linked role is created only when the role does
        not exist in your account. Connectors cannot be updated To update the connector configuration, you must delete
        all associated configuration recorders, delete the connector, and recreate it with the updated configuration.
        Tags are added at creation and cannot be updated with this operation Use TagResource and UntagResource to update
        tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InsufficientPermissionsException; MaxNumberOfConnectorsExceededException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_connector(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ConnectorApiWithRawResponse:
        return self._with_raw_response


class AsyncConnectorApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncConnectorApiWithRawResponse(client, server, auth)

    async def delete_connector(
        self,
        x_amz_target: XAmzTargetAwsConfigConnectorApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_connector(x_amz_target, request_options=request_options))

    async def get_connector(
        self, x_amz_target: XAmzTargetGetConnectorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the details of the specified connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_connector(x_amz_target, request_options=request_options))

    async def list_connectors(
        self, x_amz_target: XAmzTargetListConnectorsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of connectors depending on the filters you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_connectors(x_amz_target, request_options=request_options))

    async def put_connector(
        self, x_amz_target: XAmzTargetPutConnectorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a connector that specifies the connection between a third-party cloud service provider and Config. A
        connector is required to create a service-linked configuration recorder for a third-party cloud service provider
        using the PutThirdPartyServiceLinkedConfigurationRecorder operation. This API creates a service-linked role
        AWSServiceRoleForConfigThirdParty in your account. The service-linked role is created only when the role does
        not exist in your account. Connectors cannot be updated To update the connector configuration, you must delete
        all associated configuration recorders, delete the connector, and recreate it with the updated configuration.
        Tags are added at creation and cannot be updated with this operation Use TagResource and UntagResource to update
        tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException; InsufficientPermissionsException; MaxNumberOfConnectorsExceededException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_connector(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncConnectorApiWithRawResponse:
        return self._with_raw_response


class ConnectorApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_connector(
        self, x_amz_target: XAmzTargetAwsConfigConnectorApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteConnectorErrorBody]:
        """Deletes the specified connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConnector"),
            headers=[
                param[XAmzTargetAwsConfigConnectorApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_connector_error_mapper,
            request_options=request_options,
        )

    def get_connector(
        self, x_amz_target: XAmzTargetGetConnectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetConnectorErrorBody]:
        """Returns the details of the specified connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetConnector"),
            headers=[
                param[XAmzTargetGetConnectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_connector_error_mapper,
            request_options=request_options,
        )

    def list_connectors(
        self, x_amz_target: XAmzTargetListConnectorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListConnectorsErrorBody]:
        """Returns a list of connectors depending on the filters you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListConnectors"),
            headers=[
                param[XAmzTargetListConnectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_connectors_error_mapper,
            request_options=request_options,
        )

    def put_connector(
        self, x_amz_target: XAmzTargetPutConnectorOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutConnectorErrorBody]:
        """Creates a connector that specifies the connection between a third-party cloud service provider and Config. A
        connector is required to create a service-linked configuration recorder for a third-party cloud service provider
        using the PutThirdPartyServiceLinkedConfigurationRecorder operation. This API creates a service-linked role
        AWSServiceRoleForConfigThirdParty in your account. The service-linked role is created only when the role does
        not exist in your account. Connectors cannot be updated To update the connector configuration, you must delete
        all associated configuration recorders, delete the connector, and recreate it with the updated configuration.
        Tags are added at creation and cannot be updated with this operation Use TagResource and UntagResource to update
        tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConnector"),
            headers=[
                param[XAmzTargetPutConnectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_connector_error_mapper,
            request_options=request_options,
        )


class AsyncConnectorApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_connector(
        self,
        x_amz_target: XAmzTargetAwsConfigConnectorApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteConnectorErrorBody]:
        """Deletes the specified connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteConnector"),
            headers=[
                param[XAmzTargetAwsConfigConnectorApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_connector_error_mapper,
            request_options=request_options,
        )

    async def get_connector(
        self, x_amz_target: XAmzTargetGetConnectorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetConnectorErrorBody]:
        """Returns the details of the specified connector.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetConnector"),
            headers=[
                param[XAmzTargetGetConnectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_connector_error_mapper,
            request_options=request_options,
        )

    async def list_connectors(
        self, x_amz_target: XAmzTargetListConnectorsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListConnectorsErrorBody]:
        """Returns a list of connectors depending on the filters you specify.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListConnectors"),
            headers=[
                param[XAmzTargetListConnectorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_connectors_error_mapper,
            request_options=request_options,
        )

    async def put_connector(
        self, x_amz_target: XAmzTargetPutConnectorOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutConnectorErrorBody]:
        """Creates a connector that specifies the connection between a third-party cloud service provider and Config. A
        connector is required to create a service-linked configuration recorder for a third-party cloud service provider
        using the PutThirdPartyServiceLinkedConfigurationRecorder operation. This API creates a service-linked role
        AWSServiceRoleForConfigThirdParty in your account. The service-linked role is created only when the role does
        not exist in your account. Connectors cannot be updated To update the connector configuration, you must delete
        all associated configuration recorders, delete the connector, and recreate it with the updated configuration.
        Tags are added at creation and cannot be updated with this operation Use TagResource and UntagResource to update
        tags after creation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutConnector"),
            headers=[
                param[XAmzTargetPutConnectorOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_connector_error_mapper,
            request_options=request_options,
        )
