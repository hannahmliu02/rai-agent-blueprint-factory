"""Blueprint output schema — the primary artifact produced by the pipeline."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel

from trustx.schemas.arc import ARCClassification, GPAIATProperty
from trustx.schemas.controls import ControlMapping, ControlRecommendations


# ---------------------------------------------------------------------------
# Metadata
# ---------------------------------------------------------------------------


class BlueprintMetadata(BaseModel):
    blueprint_id: str  # UUID
    blueprint_version: str
    classification_tier: str  # e.g. "Tier 3 — High Risk"
    agent_type: str
    industry: str
    program: str
    date_generated: str  # ISO 8601
    status: str  # "draft", "review", "approved"
    generated_by: str  # "TrustX Blueprint Pipeline v1.0"


# ---------------------------------------------------------------------------
# Section 1: Overview
# ---------------------------------------------------------------------------


class WorkflowStep(BaseModel):
    step_number: int
    step_name: str
    description: str
    approval_required: bool


class ProtocolEntry(BaseModel):
    protocol: str
    role: str
    description: str


class AgentOverview(BaseModel):
    context_and_purpose: str
    how_it_works: str
    workflow_steps: list[WorkflowStep]
    protocol_architecture: list[ProtocolEntry] | None = None
    governance_layer: str


# ---------------------------------------------------------------------------
# Section 2: Agent Definition
# ---------------------------------------------------------------------------


class AgentDefinition(BaseModel):
    purpose: str
    primary_objectives: list[str]
    operational_properties: list[GPAIATProperty]
    human_oversight_mode: str
    autonomy_level: str
    trigger_model: list[str]


# ---------------------------------------------------------------------------
# Section 3: Behavior and Authority Profile
# ---------------------------------------------------------------------------


class AuthorityLimit(BaseModel):
    limit_type: str
    configuration: str


class BehaviorAuthority(BaseModel):
    allowed_behaviors: list[str]
    prohibited_behaviors: list[str]
    delegated_authority: list[AuthorityLimit]
    escalation_triggers: list[str]


# ---------------------------------------------------------------------------
# Section 5: Domain Risk Taxonomy
# ---------------------------------------------------------------------------


class DomainRisk(BaseModel):
    risk_pillar: str
    risk_category: str
    risk_type: str
    applicability: str
    present: Literal["yes", "no", "partial"]


# ---------------------------------------------------------------------------
# Section 7: Deployment Constraints
# ---------------------------------------------------------------------------


class DeploymentConstraints(BaseModel):
    environment: str
    integration_boundaries: list[str]
    security_requirements: list[str]
    approval_workflows: str
    rollback_requirements: list[str]


# ---------------------------------------------------------------------------
# Section 8: Runtime Governance
# ---------------------------------------------------------------------------


class IncidentScenario(BaseModel):
    scenario: str
    expected_response: str


class RuntimeGovernance(BaseModel):
    monitoring_requirements: list[str]
    drift_detection: str
    runtime_enforcement: list[str]
    incident_response: list[IncidentScenario]
    emergency_stop: str


# ---------------------------------------------------------------------------
# Root Blueprint
# ---------------------------------------------------------------------------


class AgentBlueprint(BaseModel):
    """The complete TrustX Agent Blueprint — the primary output artifact."""

    # Metadata
    metadata: BlueprintMetadata
    # Section 1: Agent Overview
    overview: AgentOverview
    # Section 2: Agent Definition
    definition: AgentDefinition
    # Section 3: Behavior and Authority Profile
    behavior_authority: BehaviorAuthority
    # Section 4: ARC Risk Classification
    arc_classification: ARCClassification
    # Section 5: Domain-Specific Risk Taxonomy (optional per domain)
    domain_risk_taxonomy: list[DomainRisk] | None = None
    # Section 6: Policy and Control Recommendations
    controls: ControlRecommendations
    # Section 7: Deployment Constraints
    deployment: DeploymentConstraints
    # Section 8: Runtime Governance
    runtime_governance: RuntimeGovernance
