from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AutotaskFallbackFieldMap(BaseModel):
    """Legacy-compatible ticket defaults stored on a Strategy connection.

    :param company_id: Numeric Autotask company ID used when the conversation cannot be matched to a company.
    :type company_id: int
    :param company_name: Autotask company name associated with the fallback company.
    :type company_name: str
    :param contact_id: Autotask contact ID to use when matching fails, or null if no fallback contact applies.
    :type contact_id: int
    :param queue_id: Numeric Autotask queue ID for routing a ticket when another queue is unavailable.
    :type queue_id: int
    :param ticket_title: Default title used when a title cannot be derived from the conversation.
    :type ticket_title: str
    :param ticket_priority: Numeric default Autotask priority ID for an unmatched company.
    :type ticket_priority: int
    :param ticket_priority_company_matched: Numeric fallback Autotask priority ID for a matched company.
    :type ticket_priority_company_matched: int
    :param ticket_issue_type_id: Numeric Autotask issue-type picklist ID to use as the fallback.
    :type ticket_issue_type_id: int
    :param ticket_sub_issue_type_id: Numeric Autotask sub-issue picklist ID compatible with the fallback issue type.
    :type ticket_sub_issue_type_id: int
    :param ticket_type: Numeric Autotask picklist ID for the fallback ticket type.
    :type ticket_type: int
    :param ticket_category: Numeric Autotask picklist ID for the fallback ticket category.
    :type ticket_category: int
    :param source: Numeric Autotask ticket source picklist ID used by the fallback.
    :type source: int
    :param status: Numeric Autotask ticket status picklist ID used by the fallback.
    :type status: int
    :param billing_code_id: Numeric Autotask billing code ID to apply when another code is unavailable.
    :type billing_code_id: int
    """

    company_id: int = Field(
        description="Numeric Autotask company ID used when the conversation cannot be matched to a company."
    )
    company_name: str = Field(
        description="Autotask company name associated with the fallback company."
    )
    contact_id: Optional[int] = Field(
        description="Autotask contact ID to use when matching fails, or null if no fallback contact applies."
    )
    queue_id: int = Field(
        description="Numeric Autotask queue ID for routing a ticket when another queue is unavailable."
    )
    ticket_title: str = Field(
        description="Default title used when a title cannot be derived from the conversation."
    )
    ticket_priority: int = Field(
        description="Numeric default Autotask priority ID for an unmatched company."
    )
    ticket_priority_company_matched: int = Field(
        description="Numeric fallback Autotask priority ID for a matched company."
    )
    ticket_issue_type_id: int = Field(
        description="Numeric Autotask issue-type picklist ID to use as the fallback."
    )
    ticket_sub_issue_type_id: int = Field(
        description="Numeric Autotask sub-issue picklist ID compatible with the fallback issue type."
    )
    ticket_type: int = Field(
        description="Numeric Autotask picklist ID for the fallback ticket type."
    )
    ticket_category: int = Field(
        description="Numeric Autotask picklist ID for the fallback ticket category."
    )
    source: int = Field(
        description="Numeric Autotask ticket source picklist ID used by the fallback."
    )
    status: int = Field(
        description="Numeric Autotask ticket status picklist ID used by the fallback."
    )
    billing_code_id: int = Field(
        description="Numeric Autotask billing code ID to apply when another code is unavailable."
    )
