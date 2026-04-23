"""Round-trip serialization tests for every schema model."""

from __future__ import annotations

import json

import pytest

from trustx.schemas.agent_input import AgentInput, AgentType, IndustryDomain
from trustx.schemas.arc import (
    ARCClassification,
    AutonomyLevel,
    GPAIATProperty,
    RiskDimension,
    RiskFactor,
    RiskLevel,
)
from trustx.schemas.blueprint import (
    AgentBlueprint,
    AgentDefinition,
    AgentOverview,
    AuthorityLimit,
    BehaviorAuthority,
    BlueprintMetadata,
    DeploymentConstraints,
    DomainRisk,
    IncidentScenario,
    ProtocolEntry,
    RuntimeGovernance,
    WorkflowStep,
)
from trustx.schemas.controls import Control, ControlMapping, ControlRecommendations


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def roundtrip(model: object) -> None:
    """Serialize to JSON and deserialize back; assert equality."""
    cls = type(model)
    raw = model.model_dump_json()  # type: ignore[union-attr]
    restored = cls.model_validate_json(raw)
    assert restored == model


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture
def minimal_agent_input() -> AgentInput:
    return AgentInput(
        agent_name="FAQ Bot",
        organization="Acme Corp",
        program="Customer Support",
        purpose="Answers frequently asked questions using a static knowledge base.",
        primary_objectives=[
            "Answer user questions",
            "Reduce support ticket volume",
            "Escalate unanswered questions to humans",
        ],
        agent_type=AgentType.ADVISORY,
        industry=IndustryDomain.TECHNOLOGY,
        how_it_works="User sends a question; bot retrieves the best matching FAQ answer.",
        workflow_steps=["Receive question", "Search knowledge base", "Return answer"],
        allowed_behaviors=["Read from knowledge base", "Return text responses"],
        prohibited_behaviors=["Write to any system", "Store user data"],
        external_systems=[],
        data_types_processed=["User query text"],
        human_oversight_description="Human reviews escalated unanswered questions daily.",
    )


@pytest.fixture
def full_agent_input() -> AgentInput:
    return AgentInput(
        agent_name="US Bank Commerce Agent",
        organization="US Bank",
        program="Agentic Commerce Program",
        version="v1.0",
        purpose=(
            "Executes purchasing workflows autonomously on behalf of pre-authorized consumers, "
            "interacting with merchant systems via ACP."
        ),
        primary_objectives=[
            "Execute consumer-authorized purchase transactions",
            "Enforce spending mandates and category restrictions",
            "Provide real-time transaction transparency",
            "Escalate anomalies for human review",
        ],
        agent_type=AgentType.TRANSACTION,
        industry=IndustryDomain.BANKING,
        geography="United States",
        how_it_works=(
            "The agent receives a consumer purchase intent, validates it against the standing "
            "mandate, negotiates with merchant via ACP, executes payment, and logs the transaction."
        ),
        workflow_steps=[
            "Receive purchase intent from consumer",
            "Validate intent against mandate",
            "Interact with merchant via ACP",
            "Obtain consumer approval",
            "Execute payment",
            "Log and notify",
        ],
        allowed_behaviors=[
            "Execute payments within mandate limits",
            "Query merchant APIs",
            "Read consumer preferences",
        ],
        prohibited_behaviors=[
            "Exceed mandate spending limits",
            "Store raw card numbers",
            "Act outside approved merchant categories",
        ],
        external_systems=["Merchant ACP endpoint", "Payment processor", "Fraud detection API"],
        data_types_processed=["PII", "Financial transaction data", "Consumer preferences"],
        human_oversight_description=(
            "Consumer approves each transaction via in-app prompt before execution. "
            "Compliance team reviews weekly reports."
        ),
        approval_required_steps=["Consumer approval before payment execution"],
        known_risk_factors={"Makes financial decisions": True},
        protocols=[{"name": "ACP", "role": "Merchant interaction protocol"}],
    )


@pytest.fixture
def sample_arc() -> ARCClassification:
    def dim(name: str, score: int, level: RiskLevel, just: str) -> RiskDimension:
        return RiskDimension(name=name, score=score, risk_level=level, justification=just)  # type: ignore[arg-type]

    def factor(name: str, present: str, impact: str, assess: str) -> RiskFactor:
        return RiskFactor(name=name, present=present, impact=impact, assessment=assess)  # type: ignore[arg-type]

    return ARCClassification(
        agent_properties=[
            GPAIATProperty(property_name="goal", present=True, evidence="Has defined purchase objectives"),
            GPAIATProperty(property_name="perception", present=True, evidence="Reads consumer intent and merchant responses"),
            GPAIATProperty(property_name="action", present=True, evidence="Executes payments"),
            GPAIATProperty(property_name="iteration", present=True, evidence="Retries on failure"),
            GPAIATProperty(property_name="adaptation", present=False, evidence="No learning loop present"),
            GPAIATProperty(property_name="termination", present=True, evidence="Terminates after transaction completion or failure"),
        ],
        system_classification="Full Agentic System",
        primary_autonomy=AutonomyLevel(level="L3", role="Consultant", assessment="Agent leads; consumer approves key steps"),
        secondary_autonomy=None,
        risk_dimensions=[
            dim("Autonomy", 2, RiskLevel.MEDIUM, "Consumer approves each transaction"),
            dim("Action Authority", 3, RiskLevel.HIGH, "Creates binding financial commitments"),
            dim("Blast Radius", 3, RiskLevel.HIGH, "Financial impact on consumer accounts"),
            dim("Persistence", 2, RiskLevel.MEDIUM, "Session-level state only"),
            dim("Reversibility", 3, RiskLevel.HIGH, "Payments are difficult to reverse"),
            dim("Decision Scope", 2, RiskLevel.MEDIUM, "Domain-level purchasing decisions"),
            dim("Temporal Coupling", 2, RiskLevel.MEDIUM, "Chained workflow steps"),
            dim("System Reach", 3, RiskLevel.HIGH, "Multiple external merchant and payment systems"),
            dim("Control Authority", 1, RiskLevel.LOW, "No downstream agents"),
            dim("Data Sensitivity", 3, RiskLevel.HIGH, "PII and financial data"),
            dim("Aggregation Risk", 2, RiskLevel.MEDIUM, "Transaction history profiling possible"),
            dim("Data Egress Paths", 2, RiskLevel.MEDIUM, "Payment processor receives financial data"),
        ],
        risk_factors=[
            factor("Operates without human oversight", "partially", "MEDIUM", "Consumer approval required per transaction"),
            factor("Accesses sensitive/regulated data", "yes", "HIGH", "Handles PII and financial data"),
            factor("Makes financial decisions", "yes", "CRITICAL", "Executes real payments"),
            factor("Interacts with external systems", "yes", "HIGH", "Merchant APIs and payment processor"),
            factor("Has learning/adaptation capabilities", "no", "LOW", "No ML/adaptation present"),
            factor("Can execute code or commands", "no", "LOW", "No code execution"),
            factor("Operates in safety-critical domains", "partially", "HIGH", "Financial safety-critical"),
            factor("Has persistent memory", "no", "LOW", "Stateless across sessions"),
            factor("Can modify its own behavior", "no", "LOW", "No self-modification"),
            factor("Has multi-agent coordination", "no", "LOW", "Single agent"),
        ],
        risk_factors_present_count=5,
        risk_tier=3,
        risk_tier_label="Tier 3 — High Risk",
        primary_driver="Financial transaction authority with external system reach and PII access",
        regulatory_context="Subject to PCI-DSS, GLBA, CFPB regulations",
        governance_requirement="Full ARC review, CISO sign-off, quarterly audit",
    )


@pytest.fixture
def sample_control() -> Control:
    return Control(
        id="PCL-1-001",
        name="Mandate Authorization Framework",
        policy_domain="Authorization",
        description="Requires explicit consumer authorization before any transaction.",
        policy_intent="Ensure consumer consent for all agentic actions",
        operational_control="Validate mandate scope before each action",
        sample_technical_enforcement="JWT-signed mandate checked at runtime",
        runtime="runtime",
        citation_source="NIST AI RMF",
        library="industry_agnostic",
        min_tier=2,
        required_risk_factors=["Makes financial decisions"],
        required_dimensions_high=["Action Authority"],
        applicable_domains=[],
    )


@pytest.fixture
def sample_blueprint(full_agent_input: AgentInput, sample_arc: ARCClassification) -> AgentBlueprint:
    return AgentBlueprint(
        metadata=BlueprintMetadata(
            blueprint_id="bp-commerce-agent-v1",
            blueprint_version="1.0",
            classification_tier="Tier 3 — High Risk",
            agent_type="transaction_commerce",
            industry="banking_financial_services",
            program="Agentic Commerce Program",
            date_generated="2026-04-22",
            status="draft",
            generated_by="TrustX Blueprint Pipeline v1.0",
        ),
        overview=AgentOverview(
            context_and_purpose="US Bank Commerce Agent enables autonomous purchasing on behalf of consumers.",
            how_it_works="Agent validates mandate, negotiates with merchant, executes payment.",
            workflow_steps=[
                WorkflowStep(step_number=1, step_name="Receive Intent", description="Consumer sends purchase intent", approval_required=False),
                WorkflowStep(step_number=2, step_name="Validate Mandate", description="Check spending limits and categories", approval_required=False),
                WorkflowStep(step_number=3, step_name="Execute Payment", description="Submit payment to processor", approval_required=True),
            ],
            protocol_architecture=[
                ProtocolEntry(protocol="ACP", role="Merchant interaction", description="Agentic Commerce Protocol for merchant negotiation"),
            ],
            governance_layer="TrustX Policy & Control Library v1.0",
        ),
        definition=AgentDefinition(
            purpose="Execute consumer-authorized purchases within pre-defined spending mandates.",
            primary_objectives=full_agent_input.primary_objectives,
            operational_properties=sample_arc.agent_properties,
            human_oversight_mode="Human-on-the-loop with per-transaction approval",
            autonomy_level="L3 — Consultant",
            trigger_model=["Consumer purchase intent", "Merchant ACP request"],
        ),
        behavior_authority=BehaviorAuthority(
            allowed_behaviors=full_agent_input.allowed_behaviors,
            prohibited_behaviors=full_agent_input.prohibited_behaviors,
            delegated_authority=[
                AuthorityLimit(limit_type="Spend Limit", configuration="$500 per transaction"),
                AuthorityLimit(limit_type="Category Restriction", configuration="Approved merchant categories only"),
            ],
            escalation_triggers=["Transaction exceeds 90% of limit", "Merchant category mismatch", "Fraud signal detected"],
        ),
        arc_classification=sample_arc,
        domain_risk_taxonomy=[
            DomainRisk(
                risk_pillar="Operational Risk",
                risk_category="Transaction Risk",
                risk_type="Unauthorized Transaction",
                applicability="High",
                present="yes",
            ),
        ],
        controls=ControlRecommendations(
            industry_agnostic_controls=[
                ControlMapping(
                    control_id="PCL-1-001",
                    control_name="Mandate Authorization Framework",
                    justification="Agent executes financial transactions requiring explicit consumer authorization.",
                    implemented_by="framework",
                ),
            ],
            domain_specific_controls=[
                ControlMapping(
                    control_id="FIN-OR-001",
                    control_name="Financial Transaction Audit Trail",
                    justification="Regulated financial agent must maintain immutable audit trail per GLBA.",
                    implemented_by="domain",
                ),
            ],
            justification_summary=[
                {"id": "PCL-1-001", "name": "Mandate Authorization Framework", "justification": "Agent executes financial transactions."},
                {"id": "FIN-OR-001", "name": "Financial Transaction Audit Trail", "justification": "GLBA compliance requirement."},
            ],
        ),
        deployment=DeploymentConstraints(
            environment="Production — cloud-hosted, US region",
            integration_boundaries=["Merchant ACP endpoint (external)", "Payment processor (external)", "Internal fraud API"],
            security_requirements=["TLS 1.3 for all connections", "PCI-DSS compliance", "SOC 2 Type II"],
            approval_workflows="CISO approval required before production deployment",
            rollback_requirements=["Blue-green deployment", "Transaction rollback within 24 hours"],
        ),
        runtime_governance=RuntimeGovernance(
            monitoring_requirements=["Real-time transaction monitoring", "Anomaly detection alerts", "Weekly compliance reports"],
            drift_detection="Model output drift monitored via statistical process control",
            runtime_enforcement=["OPA policy evaluation at transaction initiation", "Rate limiting per consumer"],
            incident_response=[
                IncidentScenario(
                    scenario="Unauthorized transaction detected",
                    expected_response="Freeze agent, notify consumer and compliance, initiate investigation",
                ),
            ],
            emergency_stop="Kill switch available to compliance team; disables agent within 30 seconds",
        ),
    )


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


class TestAgentInput:
    def test_minimal_roundtrip(self, minimal_agent_input: AgentInput) -> None:
        roundtrip(minimal_agent_input)

    def test_full_roundtrip(self, full_agent_input: AgentInput) -> None:
        roundtrip(full_agent_input)

    def test_enum_serialized_as_value(self, minimal_agent_input: AgentInput) -> None:
        data = json.loads(minimal_agent_input.model_dump_json())
        assert data["agent_type"] == "advisory_recommendation"
        assert data["industry"] == "technology"

    def test_optional_fields_default_none(self) -> None:
        agent = AgentInput(
            agent_name="Bot",
            organization="Org",
            program="Prog",
            purpose="Does a thing",
            primary_objectives=["Obj 1", "Obj 2", "Obj 3"],
            agent_type=AgentType.OTHER,
            industry=IndustryDomain.OTHER,
            how_it_works="Works somehow",
            workflow_steps=["Step 1"],
            allowed_behaviors=["Allowed"],
            prohibited_behaviors=["Prohibited"],
            external_systems=[],
            data_types_processed=["text"],
            human_oversight_description="Human reviews daily",
        )
        assert agent.known_risk_factors is None
        assert agent.protocols is None

    def test_yaml_loadable(self, tmp_path: pytest.TempPathFactory) -> None:
        import yaml  # type: ignore[import-untyped]

        data = {
            "agent_name": "Test Agent",
            "organization": "Test Org",
            "program": "Test Program",
            "purpose": "Test purpose.",
            "primary_objectives": ["Obj A", "Obj B", "Obj C"],
            "agent_type": "advisory_recommendation",
            "industry": "technology",
            "how_it_works": "Does something.",
            "workflow_steps": ["Step 1", "Step 2"],
            "allowed_behaviors": ["Behavior A"],
            "prohibited_behaviors": ["Behavior B"],
            "external_systems": [],
            "data_types_processed": ["text"],
            "human_oversight_description": "Human reviews outputs.",
        }
        p = tmp_path  # type: ignore[arg-type]
        yaml_file = p / "agent.yaml"  # type: ignore[operator]
        yaml_file.write_text(yaml.dump(data))
        loaded = yaml.safe_load(yaml_file.read_text())
        agent = AgentInput.model_validate(loaded)
        assert agent.agent_name == "Test Agent"


class TestARCClassification:
    def test_roundtrip(self, sample_arc: ARCClassification) -> None:
        roundtrip(sample_arc)

    def test_dimension_count(self, sample_arc: ARCClassification) -> None:
        assert len(sample_arc.risk_dimensions) == 12

    def test_factor_count(self, sample_arc: ARCClassification) -> None:
        assert len(sample_arc.risk_factors) == 10

    def test_gpai_property_count(self, sample_arc: ARCClassification) -> None:
        assert len(sample_arc.agent_properties) == 6

    def test_tier_valid(self, sample_arc: ARCClassification) -> None:
        assert sample_arc.risk_tier in (1, 2, 3, 4)

    def test_autonomy_level_valid(self, sample_arc: ARCClassification) -> None:
        assert sample_arc.primary_autonomy.level in ("L1", "L2", "L3", "L4", "L5")

    def test_invalid_dimension_count_raises(self) -> None:
        with pytest.raises(Exception):
            ARCClassification(
                agent_properties=[
                    GPAIATProperty(property_name="goal", present=True, evidence="x"),
                    GPAIATProperty(property_name="perception", present=True, evidence="x"),
                    GPAIATProperty(property_name="action", present=True, evidence="x"),
                    GPAIATProperty(property_name="iteration", present=True, evidence="x"),
                    GPAIATProperty(property_name="adaptation", present=True, evidence="x"),
                    GPAIATProperty(property_name="termination", present=True, evidence="x"),
                ],
                system_classification="Full Agentic System",
                primary_autonomy=AutonomyLevel(level="L1", role="Tool", assessment="Minimal"),
                risk_dimensions=[],  # invalid — must have 12
                risk_factors=[
                    RiskFactor(name=f"Factor {i}", present="no", impact="LOW", assessment="NA")
                    for i in range(10)
                ],
                risk_factors_present_count=0,
                risk_tier=1,
                risk_tier_label="Tier 1 — Low Risk",
                primary_driver="None",
                regulatory_context="None",
                governance_requirement="None",
            )


class TestControls:
    def test_control_roundtrip(self, sample_control: Control) -> None:
        roundtrip(sample_control)

    def test_control_mapping_roundtrip(self) -> None:
        mapping = ControlMapping(
            control_id="PCL-1-001",
            control_name="Mandate Authorization Framework",
            justification="Agent executes financial transactions.",
            implemented_by="framework",
        )
        roundtrip(mapping)

    def test_control_recommendations_roundtrip(self) -> None:
        recs = ControlRecommendations(
            industry_agnostic_controls=[
                ControlMapping(
                    control_id="PCL-1-001",
                    control_name="Mandate Authorization Framework",
                    justification="Justification A",
                    implemented_by="framework",
                )
            ],
            domain_specific_controls=[],
            justification_summary=[{"id": "PCL-1-001", "name": "Mandate Authorization Framework", "justification": "Justification A"}],
        )
        roundtrip(recs)

    def test_min_tier_bounds(self) -> None:
        with pytest.raises(Exception):
            Control(
                id="BAD-001",
                name="Bad Control",
                policy_domain="X",
                description="X",
                policy_intent="X",
                operational_control="X",
                sample_technical_enforcement="X",
                runtime="runtime",
                citation_source="X",
                library="industry_agnostic",
                min_tier=0,  # invalid — must be 1-4
            )

    def test_runtime_literal(self, sample_control: Control) -> None:
        data = json.loads(sample_control.model_dump_json())
        assert data["runtime"] in ("runtime", "non-runtime", "hybrid")


class TestAgentBlueprint:
    def test_roundtrip(self, sample_blueprint: AgentBlueprint) -> None:
        roundtrip(sample_blueprint)

    def test_all_sections_present(self, sample_blueprint: AgentBlueprint) -> None:
        assert sample_blueprint.metadata is not None
        assert sample_blueprint.overview is not None
        assert sample_blueprint.definition is not None
        assert sample_blueprint.behavior_authority is not None
        assert sample_blueprint.arc_classification is not None
        assert sample_blueprint.controls is not None
        assert sample_blueprint.deployment is not None
        assert sample_blueprint.runtime_governance is not None

    def test_json_is_valid(self, sample_blueprint: AgentBlueprint) -> None:
        raw = sample_blueprint.model_dump_json()
        parsed = json.loads(raw)
        assert isinstance(parsed, dict)
        assert "metadata" in parsed
        assert "arc_classification" in parsed

    def test_domain_taxonomy_optional(self, sample_blueprint: AgentBlueprint) -> None:
        # Should serialize even when domain_risk_taxonomy is None
        bp_no_taxonomy = sample_blueprint.model_copy(update={"domain_risk_taxonomy": None})
        roundtrip(bp_no_taxonomy)

    def test_workflow_steps_ordered(self, sample_blueprint: AgentBlueprint) -> None:
        steps = sample_blueprint.overview.workflow_steps
        for i, step in enumerate(steps, start=1):
            assert step.step_number == i
