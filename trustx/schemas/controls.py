"""Controls library schema — policy controls and their mappings."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class Control(BaseModel):
    id: str  # e.g. "PCL-1-001" or "FIN-OR-001"
    name: str
    policy_domain: str
    description: str
    policy_intent: str
    operational_control: str
    sample_technical_enforcement: str
    runtime: Literal["runtime", "non-runtime", "hybrid"]
    citation_source: str
    library: Literal["industry_agnostic", "financial"]

    # Mapping rules — which tiers and properties trigger this control
    min_tier: int = Field(ge=1, le=4, description="Minimum risk tier that requires this control")
    required_risk_factors: list[str] = Field(
        default_factory=list,
        description="Risk factors that make this control applicable",
    )
    required_dimensions_high: list[str] = Field(
        default_factory=list,
        description="Dimensions that must score High for this control to apply",
    )
    applicable_domains: list[str] = Field(
        default_factory=list,
        description="If non-empty, only applies to these industry domains",
    )


class ControlMapping(BaseModel):
    control_id: str
    control_name: str
    justification: str
    implemented_by: str  # "framework", "domain", "operational", "framework + domain"


class ControlRecommendations(BaseModel):
    industry_agnostic_controls: list[ControlMapping]
    domain_specific_controls: list[ControlMapping]
    justification_summary: list[dict[str, str]]  # [{id, name, justification}]
