from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_source import EventSourceOrStr
from .enums.maximum_execution_frequency import MaximumExecutionFrequencyOrStr
from .enums.message_type import MessageTypeOrStr


class SourceDetail(SdkBaseModel):
    event_source: Optional[EventSourceOrStr] = Field(default=UNSET, alias="EventSource")
    """The source of the event, such as an Amazon Web Services service, that triggers Config to evaluate your Amazon Web
    Services resources."""

    message_type: Optional[MessageTypeOrStr] = Field(default=UNSET, alias="MessageType")
    """The type of notification that triggers Config to run an evaluation for a rule. You can specify the following
    notification types: ConfigurationItemChangeNotification - Triggers an evaluation when Config delivers a
    configuration item as a result of a resource change. OversizedConfigurationItemChangeNotification - Triggers an
    evaluation when Config delivers an oversized configuration item. Config may generate this notification type when a
    resource changes and the notification exceeds the maximum size allowed by Amazon SNS. ScheduledNotification -
    Triggers a periodic evaluation at the frequency sp"""

    maximum_execution_frequency: Optional[MaximumExecutionFrequencyOrStr] = Field(
        default=UNSET, alias="MaximumExecutionFrequency"
    )
    """The frequency at which you want Config to run evaluations for a custom rule with a periodic trigger. If you
    specify a value for MaximumExecutionFrequency, then MessageType must use the ScheduledNotification value. By
    default, rules with a periodic trigger are evaluated every 24 hours. To change the frequency, specify a valid value
    for the MaximumExecutionFrequency parameter. Based on the valid value you choose, Config runs evaluations once for
    each valid value. For example, if you choose Three_Hours, Config runs evaluations once every three hours. In this
    case, Three_Hours is the frequency of"""


class SourceDetailDict(TypedDict):
    event_source: NotRequired[EventSourceOrStr]
    message_type: NotRequired[MessageTypeOrStr]
    maximum_execution_frequency: NotRequired[MaximumExecutionFrequencyOrStr]
