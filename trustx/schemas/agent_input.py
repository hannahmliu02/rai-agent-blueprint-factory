"""Agent description input schema — what the user provides to the pipeline."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class IndustryDomain(str, Enum):
    BANKING = "banking_financial_services"
    HEALTHCARE = "healthcare"
    LEGAL = "legal"
    INSURANCE = "insurance"
    GOVERNMENT = "government"
    RETAIL = "retail"
    TECHNOLOGY = "technology"
    EDUCATION = "education"
    OTHER = "other"


class AgentType(str, Enum):
    TRANSACTION = "transaction_commerce"
    ADVISORY = "advisory_recommendation"
    MONITORING = "monitoring_surveillance"
    PROCESSING = "document_processing"
    TRIAGE = "triage_routing"
    RESEARCH = "research_analysis"
    COMPLIANCE = "compliance_regulatory"
    OTHER = "other"


class AgentInput(BaseModel):
    """What the user provides to describe the agent they want classified and blueprinted."""

    # Identity
    agent_name: str = Field(description="Name of the agent")
    organization: str = Field(description="Organization deploying the agent")
    program: str = Field(description="Program or initiative this agent belongs to")
    version: str = Field(default="v1.0")

    # Purpose
    purpose: str = Field(description="1-3 sentence description of what the agent does")
    primary_objectives: list[str] = Field(description="List of 3-8 primary objectives")
    agent_type: AgentType
    industry: IndustryDomain
    geography: str = Field(default="United States", description="Primary operating geography")

    # Operational description
    how_it_works: str = Field(description="Narrative of how the agent operates end-to-end")
    workflow_steps: list[str] = Field(description="Ordered list of steps in the agent's workflow")

    # Behaviors
    allowed_behaviors: list[str] = Field(description="What the agent IS allowed to do")
    prohibited_behaviors: list[str] = Field(description="What the agent is NOT allowed to do")

    # System interactions
    external_systems: list[str] = Field(
        description="External APIs, services, or systems the agent calls"
    )
    data_types_processed: list[str] = Field(
        description="Types of data the agent handles (PII, financial, health, etc.)"
    )

    # Human oversight
    human_oversight_description: str = Field(
        description="How humans oversee or interact with the agent"
    )
    approval_required_steps: list[str] = Field(
        default_factory=list,
        description="Steps requiring human approval before execution",
    )

    # Optional: user can pre-supply answers to ARC dimensions if known
    known_risk_factors: Optional[dict[str, bool]] = Field(
        default=None,
        description="Pre-answered risk factors if the user already knows them",
    )

    # Optional: protocols or standards the agent uses
    protocols: Optional[list[dict[str, str]]] = Field(
        default=None,
        description="Protocols the agent implements, e.g. [{name: 'ACP', role: 'commerce interaction'}]",
    )

    model_config = {"use_enum_values": True}
