from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.evaluation_mode_start_resource_evaluation_request import EvaluationModeStartResourceEvaluationRequestOrStr
from .evaluation_context import EvaluationContext, EvaluationContextDict
from .resource_details import ResourceDetails, ResourceDetailsDict


class StartResourceEvaluationRequest(SdkBaseModel):
    resource_details: ResourceDetails = Field(alias="ResourceDetails")
    evaluation_context: Optional[EvaluationContext] = Field(default=UNSET, alias="EvaluationContext")
    evaluation_mode: EvaluationModeStartResourceEvaluationRequestOrStr = Field(alias="EvaluationMode")
    """The mode of an evaluation. The only valid value for this API is PROACTIVE."""

    evaluation_timeout: Optional[int] = Field(default=UNSET, alias="EvaluationTimeout")
    """The timeout for an evaluation. The default is 900 seconds. You cannot specify a number greater than 3600. If you
    specify 0, Config uses the default."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A client token is a unique, case-sensitive string of up to 64 ASCII characters. To make an idempotent API request
    using one of these actions, specify a client token in the request. Avoid reusing the same client token for other API
    requests. If you retry a request that completed successfully using the same client token and the same parameters,
    the retry succeeds without performing any further actions. If you retry a successful request using the same client
    token, but one or more of the parameters are different, other than the Region or Availability Zone, the retry fails
    with an IdempotentParame"""


class StartResourceEvaluationRequestDict(TypedDict):
    resource_details: ResourceDetailsDict
    evaluation_context: NotRequired[EvaluationContextDict]
    evaluation_mode: EvaluationModeStartResourceEvaluationRequestOrStr
    evaluation_timeout: NotRequired[int]
    client_token: NotRequired[str]
