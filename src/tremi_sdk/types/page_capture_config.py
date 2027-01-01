from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class PageCaptureConfig(BaseModel):
    """Deployment-owned capture and transport overrides. Omission uses built-in defaults.

    :param max_facts: Standalone labeled facts, independent of repeated records. Default 100., defaults to None
    :type max_facts: int, optional
    :param max_visible_pairs: Additional visible label and value pairs. Default 60 in the current Chrome extension., defaults to None
    :type max_visible_pairs: int, optional
    :param max_text_blocks: Short visible text blocks. Default 12., defaults to None
    :type max_text_blocks: int, optional
    :param max_headings: Page headings. Default 6., defaults to None
    :type max_headings: int, optional
    :param max_controls: Editable controls offered for review, independent of observed fields. Default 20., defaults to None
    :type max_controls: int, optional
    :param max_collections: Repeated groups per page. Default 8., defaults to None
    :type max_collections: int, optional
    :param max_records_per_collection: Records observed per group, independent of run admission. Default 2000., defaults to None
    :type max_records_per_collection: int, optional
    :param max_fields_per_record: Fields observed per repeated record. Default 32., defaults to None
    :type max_fields_per_record: int, optional
    :param max_candidates_per_scan: Candidates inspected per ordinary scan. Collection traversal has separate bounds. Default 224 in the current Chrome extension., defaults to None
    :type max_candidates_per_scan: int, optional
    :param max_label_length: UTF-16 units per field label. Default 96., defaults to None
    :type max_label_length: int, optional
    :param max_value_length: UTF-16 units per observed value. Longer values cannot be used as complete evidence. Default 512., defaults to None
    :type max_value_length: int, optional
    :param max_selection_length: UTF-16 units of browser selection. Default 512., defaults to None
    :type max_selection_length: int, optional
    :param max_options_per_control: Options observed per native control. Default 40., defaults to None
    :type max_options_per_control: int, optional
    :param max_heading_length: UTF-16 units per heading or page title. Default 160., defaults to None
    :type max_heading_length: int, optional
    :param max_text_length: UTF-16 units per short text block or loose visible pair. Default 180., defaults to None
    :type max_text_length: int, optional
    :param max_page_evidence_bytes: Combined page evidence in compact UTF-8 JSON. The server enforces this limit across all pages. Default 1,048,576 bytes., defaults to None
    :type max_page_evidence_bytes: int, optional
    :param max_page_nodes: Nodes per page and across all pages together. The server enforces this limit. Default 16,384 nodes., defaults to None
    :type max_page_nodes: int, optional
    :param max_operation_request_bytes: Managed operation body size. The server enforces this limit independently on transmitted and decoded bodies. Default 2,097,152 bytes., defaults to None
    :type max_operation_request_bytes: int, optional
    :param gzip_threshold_bytes: The Chrome extension compresses serialized operation JSON above this UTF-8 byte count. The server accepts either encoding within its size limits. Default 65,536 bytes., defaults to None
    :type gzip_threshold_bytes: int, optional
    """

    max_facts: Optional[int] = Field(
        default=None,
        description="Standalone labeled facts, independent of repeated records. Default 100.",
    )
    max_visible_pairs: Optional[int] = Field(
        default=None,
        description="Additional visible label and value pairs. Default 60 in the current Chrome extension.",
    )
    max_text_blocks: Optional[int] = Field(
        default=None, description="Short visible text blocks. Default 12."
    )
    max_headings: Optional[int] = Field(
        default=None, description="Page headings. Default 6."
    )
    max_controls: Optional[int] = Field(
        default=None,
        description="Editable controls offered for review, independent of observed fields. Default 20.",
    )
    max_collections: Optional[int] = Field(
        default=None, description="Repeated groups per page. Default 8."
    )
    max_records_per_collection: Optional[int] = Field(
        default=None,
        description="Records observed per group, independent of run admission. Default 2000.",
    )
    max_fields_per_record: Optional[int] = Field(
        default=None, description="Fields observed per repeated record. Default 32."
    )
    max_candidates_per_scan: Optional[int] = Field(
        default=None,
        description="Candidates inspected per ordinary scan. Collection traversal has separate bounds. Default 224 in the current Chrome extension.",
    )
    max_label_length: Optional[int] = Field(
        default=None, description="UTF-16 units per field label. Default 96."
    )
    max_value_length: Optional[int] = Field(
        default=None,
        description="UTF-16 units per observed value. Longer values cannot be used as complete evidence. Default 512.",
    )
    max_selection_length: Optional[int] = Field(
        default=None, description="UTF-16 units of browser selection. Default 512."
    )
    max_options_per_control: Optional[int] = Field(
        default=None, description="Options observed per native control. Default 40."
    )
    max_heading_length: Optional[int] = Field(
        default=None, description="UTF-16 units per heading or page title. Default 160."
    )
    max_text_length: Optional[int] = Field(
        default=None,
        description="UTF-16 units per short text block or loose visible pair. Default 180.",
    )
    max_page_evidence_bytes: Optional[int] = Field(
        default=None,
        description="Combined page evidence in compact UTF-8 JSON. The server enforces this limit across all pages. Default 1,048,576 bytes.",
    )
    max_page_nodes: Optional[int] = Field(
        default=None,
        description="Nodes per page and across all pages together. The server enforces this limit. Default 16,384 nodes.",
    )
    max_operation_request_bytes: Optional[int] = Field(
        default=None,
        description="Managed operation body size. The server enforces this limit independently on transmitted and decoded bodies. Default 2,097,152 bytes.",
    )
    gzip_threshold_bytes: Optional[int] = Field(
        default=None,
        description="The Chrome extension compresses serialized operation JSON above this UTF-8 byte count. The server accepts either encoding within its size limits. Default 65,536 bytes.",
    )
