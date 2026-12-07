"""Dre Hill's Strategic Ramp Plan: the business lens every DreAnalytica MCP server carries.

Single source of truth for the plan (2-slide deck, 2026-12-07): Listen / Learn / Lead across
Ideation, Implementation and Operation, and the Strategic Prioritization Tollgate Framework.

Principle-based, not rule-based. Nothing here scores, blocks or passes work on a fixed cutoff.
``review_tollgate`` reports what a stage still has to define (open questions) and what the plan
says about what was given (observations); the human holding the decision makes the call.

Portable by design: standard library only and no import of the ``mcp`` package (the server
passes its FastMCP object to ``register``), so this one file can be copied next to any
DreAnalytica MCP server without change, like ``mcp_curiosity_tools.py``.
"""
from __future__ import annotations

import json
from typing import Any

VERSION = "2026-12-07"
TITLE = "Dre Hill Strategic Ramp Plan"
RESOURCE_URI = "dreanalytica://strategic-ramp-plan"
TOOL_NAMES = ("get_strategic_ramp_plan", "review_tollgate")
PROMPT_NAME = "strategic_ramp_review"

# ── Slide 1: the ramp ────────────────────────────────────────────────────────
HORIZONS = (
    {"id": "business_partner", "label": "Business Partner", "horizon": "90 days", "phase": "Ideation"},
    {"id": "reliable_resource", "label": "Reliable Resource", "horizon": "18 months", "phase": "Implementation"},
    {"id": "trusted_advisor", "label": "Trusted Advisor", "horizon": "2+ years", "phase": "Operation"},
)

RAMP = {
    "listen": {
        "Engage key stakeholders": {
            "Leaders and peers": [
                "Understand objectives and core competencies",
                "Align on expectations",
            ],
            "Direct reports": [
                "Understand individual objectives and interests",
            ],
        },
        "Identify past successes and failures": [
            "Clearly define success",
            "Perform a start, stop, continue analysis",
            "Develop BI tools and baseline reporting",
        ],
        "Prioritize the current portfolio": [
            "Develop an understanding of in-flight projects",
            "Identify off-ramps for projects that are non-strategic",
            "Reallocate resources where appropriate",
        ],
    },
    "learn": {
        "Build business acumen": {
            "Gaps between current state and future state": ["Competencies", "Technology", "Processes"],
        },
        "Design a gap closure roadmap": {
            "Stratify strategic objectives into 3 buckets": [
                "Now: achievable with current competencies",
                "Next: achievable with minimal investment in development or consulting",
                "Not Yet: achievable with significant investment",
            ],
        },
        "Build bridges": [
            "Align strategic priorities where appropriate",
            "Identify opportunities for shared wins",
            "Share lessons learned and resources for success",
        ],
    },
    "lead": {
        "Recommend alternative paths to success": [
            "Provide a strategic attack plan",
            "Share the prioritization framework",
            "Document objectives and key results",
        ],
        "Manage expectations": [
            "Provide proactive, actionable updates",
            "Request specific executive support to remove roadblocks",
            "Quantify risk and provide a recommendation for mitigation",
        ],
        "Articulate impact": [
            "Implement the value capture framework",
            "Provide insights in a dynamic environment",
            "Execute on an improve-and-simplify plan of action",
        ],
    },
}

GAP_BUCKETS = {
    "now": "Achievable with current competencies",
    "next": "Achievable with minimal investment in development or consulting",
    "not_yet": "Achievable with significant investment",
}

# ── Slide 2: Strategic Prioritization, Tollgate Framework ────────────────────
OPERATIONS_PARTNERS = (
    "Finance", "Vendor and product managers", "D&A", "Technology enablement", "Governance",
)

# Each stage: its project-progression item, its value-progression item, the items that must be
# clearly defined there (record field -> the question the slide asks), and who is engaged.
# Engaged parties by stage follow the slide's left-to-right layout (an inference from the layout).
TOLLGATES = (
    {
        "id": "tollgate_1",
        "label": "Tollgate 1",
        "project_progression": "Objective",
        "value_progression": None,
        "must_define": {
            "objective": "What is the objective?",
            "risk_mitigated": "What is the risk being mitigated?",
            "customer_problem": "What is the customer problem being solved?",
        },
        "engaged_parties": ("Sponsor", "Product Owner", "D&A / BP&A"),
    },
    {
        "id": "tollgate_2",
        "label": "Tollgate 2",
        "project_progression": "Key Result",
        "value_progression": "Qualitative and quantitative value",
        "must_define": {
            "key_result": "What is the key result?",
            "success_definition": "How is success defined and measured?",
            "measured_by": "As measured by what?",
            "qualitative_value": "What is the qualitative value?",
            "quantitative_value": "What is the quantitative value?",
        },
        "engaged_parties": ("Sponsor", "Operations Partners"),
    },
    {
        "id": "implementation",
        "label": "Implementation",
        "project_progression": "As Measured By",
        "value_progression": "Executive update",
        "must_define": {
            "executive_update": "What does the executive update say about progress against the key result?",
        },
        "engaged_parties": ("Sponsor", "Project Manager", "Operations Partners"),
    },
    {
        "id": "post_implementation",
        "label": "Post-Implementation",
        "project_progression": "Value Capture",
        "value_progression": "Actual value",
        "must_define": {
            "actual_value": "What value was actually captured, as measured by the agreed measure?",
            "expected_payback_period_days": "What is the expected payback period?",
            "post_implementation_period_days": "How long is the post-implementation period?",
        },
        "engaged_parties": ("Sponsor", "Project Manager", "Operations Partners"),
    },
    {
        "id": "continuation",
        "label": "Continuation",
        "project_progression": "BAU Reporting",
        "value_progression": "Operational value",
        "must_define": {
            "operational_value": "What operational value does the work keep delivering?",
            "bau_reporting": "Where does it show up in business-as-usual reporting?",
        },
        "engaged_parties": ("Sponsor", "Project Manager", "Operations Partners"),
    },
)
_STAGES = {t["id"]: t for t in TOLLGATES}

MONITORING = {
    "risk_materially_mitigated": "Has the risk been materially mitigated?",
    "solution_effective": "Has the proposed solution been effective?",
    "cost_worth_benefit": "Was the cost worth the benefit?",
}
MONITORED_STAGES = ("post_implementation", "continuation")

NOTES = (
    "The post-implementation period should be no less than the expected payback period.",
    "Operations partners include finance, vendor and product managers, D&A, technology "
    "enablement, and governance.",
)

# How an engine or agent applies the plan. Principles, not cutoffs.
PRINCIPLES = (
    "Frame work by horizon: Business Partner (90 days, ideation), Reliable Resource (18 months, "
    "implementation), Trusted Advisor (2+ years, operation).",
    "Listen before learning and learn before leading: understand objectives, past successes and "
    "failures, and the in-flight portfolio before recommending a path.",
    "Place each strategic objective in Now, Next or Not Yet by the investment it needs, judged "
    "from the evidence at hand, not a fixed threshold.",
    "Carry every initiative through the tollgates with an Objective, a Key Result and what it is "
    "As Measured By, and capture qualitative and quantitative value.",
    "Name off-ramps for non-strategic work and reallocate resources where appropriate.",
    "Quantify risk and recommend a mitigation; give proactive, actionable updates.",
    "Keep monitoring after delivery: was the risk materially mitigated, was the solution "
    "effective, was the cost worth the benefit.",
    "Say what is not yet defined rather than invent it. The engine frames; the human decides.",
)

MCP_INSTRUCTIONS = (
    "Dre Hill's Strategic Ramp Plan is the business lens for this work: frame by horizon "
    "(Business Partner 90 days, Reliable Resource 18 months, Trusted Advisor 2+ years) and by "
    "Listen, Learn, Lead; carry initiatives through Tollgate 1, Tollgate 2, Implementation, "
    "Post-Implementation and Continuation with an Objective, Key Result, As Measured By and value "
    f"capture. Read {RESOURCE_URI}, call get_strategic_ramp_plan, or call review_tollgate."
)

SECTIONS = ("all", "ramp", "tollgates", "monitoring", "principles")


def as_dict(section: str = "all") -> dict:
    """The plan as plain data; ``section`` narrows it to one part."""
    section = (section or "all").strip().lower()
    if section not in SECTIONS:
        raise ValueError(f"Unknown section '{section}'. Valid: {', '.join(SECTIONS)}")
    parts = {
        "ramp": {"horizons": [dict(h) for h in HORIZONS], "listen_learn_lead": RAMP, "gap_buckets": GAP_BUCKETS},
        "tollgates": {
            "stages": [{**t, "must_define": dict(t["must_define"]), "engaged_parties": list(t["engaged_parties"])}
                       for t in TOLLGATES],
            "operations_partners": list(OPERATIONS_PARTNERS),
            "notes": list(NOTES),
        },
        "monitoring": {"questions": dict(MONITORING), "stages": list(MONITORED_STAGES)},
        "principles": list(PRINCIPLES),
    }
    out = {"version": VERSION, "title": TITLE}
    out.update(parts if section == "all" else {section: parts[section]})
    return out


def _md_tree(node: Any, depth: int) -> list[str]:
    pad = "  " * depth
    if isinstance(node, dict):
        lines: list[str] = []
        for key, child in node.items():
            lines.append(f"{pad}- {key}")
            lines.extend(_md_tree(child, depth + 1))
        return lines
    return [f"{pad}- {item}" for item in node]


def as_markdown() -> str:
    lines = [f"# {TITLE}", "", f"Version: {VERSION}", "", "## Horizons"]
    lines += [f"- {h['label']}: {h['horizon']} ({h['phase']})" for h in HORIZONS]
    for verb in ("listen", "learn", "lead"):
        lines += ["", f"## {verb.title()}"] + _md_tree(RAMP[verb], 0)
    lines += ["", "## Tollgate framework"]
    for t in TOLLGATES:
        lines += ["", f"### {t['label']}", f"- Project progression: {t['project_progression']}"]
        if t["value_progression"]:
            lines.append(f"- Value progression: {t['value_progression']}")
        lines.append("- Must be clearly defined:")
        lines += [f"  - {q}" for q in t["must_define"].values()]
        lines.append(f"- Engaged parties: {', '.join(t['engaged_parties'])}")
    lines += ["", "## Monitoring"] + [f"- {q}" for q in MONITORING.values()]
    lines += ["", "## Notes"] + [f"- {n}" for n in NOTES]
    lines += ["", "## How engines apply it"] + [f"- {p}" for p in PRINCIPLES]
    return "\n".join(lines)


def _defined(value: Any) -> bool:
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, tuple, dict)):
        return bool(value)
    return True


def _days(value: Any) -> float | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value.strip())
        except ValueError:
            return None
    return None


def review_tollgate(stage: str, record: dict | None = None) -> dict:
    """Read a tollgate record against the plan.

    Returns what the stage asks, which items are defined, the open questions still to answer,
    and observations drawn from the plan. ``status`` is DEFINED when every must-define item is
    present and OPEN otherwise; it is a description, never a pass or fail.
    """
    stage_id = (stage or "").strip().lower().replace("-", "_").replace(" ", "_")
    if stage_id not in _STAGES:
        raise ValueError(f"Unknown stage '{stage}'. Valid: {', '.join(_STAGES)}")
    if record is not None and not isinstance(record, dict):
        raise ValueError("record must be an object of field -> value")
    record = record or {}
    gate = _STAGES[stage_id]

    defined = [f for f in gate["must_define"] if _defined(record.get(f))]
    open_questions = [q for f, q in gate["must_define"].items() if f not in defined]
    observations: list[str] = []

    if stage_id in MONITORED_STAGES:
        answers = record.get("monitoring") if isinstance(record.get("monitoring"), dict) else {}
        for key, question in MONITORING.items():
            if not _defined(answers.get(key)):
                open_questions.append(question)

    payback = _days(record.get("expected_payback_period_days"))
    window = _days(record.get("post_implementation_period_days"))
    if payback is not None and window is not None and window < payback:
        observations.append(
            f"The post-implementation period ({window:g} days) is shorter than the expected payback "
            f"period ({payback:g} days); the plan says it should be no less, so actual value may "
            "not be visible yet.")

    bucket = record.get("gap_bucket")
    if _defined(bucket) and str(bucket).strip().lower().replace(" ", "_") not in GAP_BUCKETS:
        observations.append(f"gap_bucket '{bucket}' is not one of Now, Next or Not Yet.")
    horizon = record.get("horizon")
    if _defined(horizon) and str(horizon).strip().lower().replace(" ", "_") not in {h["id"] for h in HORIZONS}:
        observations.append(f"horizon '{horizon}' is not one of Business Partner, Reliable Resource or Trusted Advisor.")

    known = set(gate["must_define"]) | {"monitoring", "gap_bucket", "horizon", "engaged_parties"}
    known |= {f for t in TOLLGATES for f in t["must_define"]}
    ignored = sorted(k for k in record if k not in known)

    return {
        "version": VERSION,
        "stage": stage_id,
        "label": gate["label"],
        "project_progression": gate["project_progression"],
        "value_progression": gate["value_progression"],
        "status": "DEFINED" if not open_questions else "OPEN",
        "defined": defined,
        "open_questions": open_questions,
        "observations": observations,
        "engaged_parties": list(gate["engaged_parties"]),
        "ignored_fields": ignored,
    }


def prompt_text(subject: str = "") -> str:
    """A prompt that frames a piece of work through the plan."""
    about = f" for: {subject.strip()}" if subject and subject.strip() else ""
    return (
        f"Frame this work through {TITLE}{about}.\n"
        "1. Horizon: is this Business Partner (90 days), Reliable Resource (18 months) or Trusted "
        "Advisor (2+ years) work?\n"
        "2. Listen: whose objectives does it serve, what has succeeded or failed before, and what "
        "should start, stop or continue?\n"
        "3. Learn: what gap does it close (competencies, technology, processes), and is it Now, "
        "Next or Not Yet?\n"
        "4. Lead: the recommended path, the risk quantified with a mitigation, and the update the "
        "decision-maker needs.\n"
        "5. Tollgates: state the Objective, Key Result, As Measured By, and the qualitative and "
        "quantitative value; say which stage it is at and what is still undefined.\n"
        "6. Monitoring: has the risk been materially mitigated, has the solution been effective, "
        "was the cost worth the benefit?\n"
        "Say plainly what is not known. The human makes the decision."
    )


def register(mcp: Any) -> list[str]:
    """Add the plan's tools, resource and (where supported) prompt to a FastMCP server."""
    read_only = {"readOnlyHint": True, "destructiveHint": False, "idempotentHint": True, "openWorldHint": False}

    @mcp.tool(name="get_strategic_ramp_plan", annotations={"title": "Get Strategic Ramp Plan", **read_only})
    async def get_strategic_ramp_plan(section: str = "all") -> str:
        """Return Dre Hill's Strategic Ramp Plan as JSON.

        section: one of all, ramp (horizons, Listen/Learn/Lead, Now/Next/Not Yet), tollgates
        (stages, what each must define, engaged parties), monitoring, principles.
        """
        try:
            return json.dumps(as_dict(section), indent=2)
        except ValueError as exc:
            return json.dumps({"error": str(exc)})

    @mcp.tool(name="review_tollgate", annotations={"title": "Review Tollgate", **read_only})
    async def review_tollgate_tool(stage: str, record: dict | None = None) -> str:
        """Read a tollgate record against the Strategic Ramp Plan. Pure; changes nothing.

        stage: tollgate_1, tollgate_2, implementation, post_implementation or continuation.
        record: any of objective, risk_mitigated, customer_problem, key_result,
        success_definition, measured_by, qualitative_value, quantitative_value,
        executive_update, actual_value, expected_payback_period_days,
        post_implementation_period_days, operational_value, bau_reporting, gap_bucket
        (now/next/not_yet), horizon (business_partner/reliable_resource/trusted_advisor), and
        monitoring {risk_materially_mitigated, solution_effective, cost_worth_benefit}.
        Returns status DEFINED or OPEN, the open questions and observations. Nothing is
        scored or blocked.
        """
        try:
            return json.dumps(review_tollgate(stage, record), indent=2)
        except ValueError as exc:
            return json.dumps({"error": str(exc)})

    @mcp.resource(RESOURCE_URI, name="strategic-ramp-plan",
                  description="Dre Hill's Strategic Ramp Plan: Listen/Learn/Lead and the tollgate framework.",
                  mime_type="text/markdown")
    def strategic_ramp_plan_resource() -> str:
        return as_markdown()

    registered = list(TOOL_NAMES)
    prompt = getattr(mcp, "prompt", None)
    if callable(prompt):
        @prompt(name=PROMPT_NAME, description="Frame a piece of work through the Strategic Ramp Plan.")
        def strategic_ramp_review(subject: str = "") -> str:
            return prompt_text(subject)
        registered.append(PROMPT_NAME)
    return registered
