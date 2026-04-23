"""ARC (Agent Risk Classification) schema — risk scoring output models."""

from __future__ import annotations

from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


# ---------------------------------------------------------------------------
# GPA+IAT
# ---------------------------------------------------------------------------


class GPAIATProperty(BaseModel):
    property_name: Literal["goal", "perception", "action", "iteration", "adaptation", "termination"]
    present: bool
    evidence: str


# ---------------------------------------------------------------------------
# Autonomy
# ---------------------------------------------------------------------------


class AutonomyLevel(BaseModel):
    level: Literal["L1", "L2", "L3", "L4", "L5"]
    role: str  # e.g. "Consultant", "Approver", "Executor"
    assessment: str


# ---------------------------------------------------------------------------
# 12 Risk Dimensions
# ---------------------------------------------------------------------------

RISK_DIMENSION_NAMES = (
    "Autonomy",
    "Action Authority",
    "Blast Radius",
    "Persistence",
    "Reversibility",
    "Decision Scope",
    "Temporal Coupling",
    "System Reach",
    "Control Authority",
    "Data Sensitivity",
    "Aggregation Risk",
    "Data Egress Paths",
)


class RiskDimension(BaseModel):
    name: str
    score: Literal[1, 2, 3]  # 1=Low, 2=Medium, 3=High
    risk_level: RiskLevel
    justification: str


# ---------------------------------------------------------------------------
# 10 Risk Factors
# ---------------------------------------------------------------------------

RISK_FACTOR_NAMES = (
    "Operates without human oversight",
    "Accesses sensitive/regulated data",
    "Makes financial decisions",
    "Interacts with external systems",
    "Has learning/adaptation capabilities",
    "Can execute code or commands",
    "Operates in safety-critical domains",
    "Has persistent memory",
    "Can modify its own behavior",
    "Has multi-agent coordination",
)


class RiskFactor(BaseModel):
    name: str
    present: Literal["yes", "no", "partially"]
    impact: str  # LOW, MEDIUM, HIGH, CRITICAL
    assessment: str


# ---------------------------------------------------------------------------
# Full ARC Classification output
# ---------------------------------------------------------------------------


class ARCClassification(BaseModel):
    """Complete ARC risk classification output."""

    # GPA+IAT — exactly 6 properties
    agent_properties: list[GPAIATProperty] = Field(min_length=6, max_length=6)
    system_classification: str  # e.g. "Full Agentic System"

    # Autonomy
    primary_autonomy: AutonomyLevel
    secondary_autonomy: AutonomyLevel | None = None

    # 12 dimensions — exactly 12
    risk_dimensions: list[RiskDimension] = Field(min_length=12, max_length=12)

    # 10 risk factors — exactly 10
    risk_factors: list[RiskFactor] = Field(min_length=10, max_length=10)
    risk_factors_present_count: int

    # Final determination
    risk_tier: Literal[1, 2, 3, 4]
    risk_tier_label: str  # e.g. "Tier 3 — High Risk"
    primary_driver: str
    regulatory_context: str
    governance_requirement: str
