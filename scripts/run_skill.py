#!/usr/bin/env python3
"""Python runner and input validator for pro-gtd-weekly-review-system."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "482",
  "slug": "pro-gtd-weekly-review-system",
  "title": "Implementing Getting Things Done (GTD) Capture and Weekly Reviews",
  "description": "Designs a practical, tool-agnostic Getting Things Done (GTD) workflow featuring frictionless capture, next-action processing, and a reliable 45-minute Weekly Review.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Preferred Tooling",
      "detail": "Task manager, notes app, and calendar currently in use (or willingness to use simple tools)."
    },
    {
      "field": "Active Inboxes",
      "detail": "All places where commitments arrive (email, Slack/Teams, physical mail, notes, voice memos)."
    },
    {
      "field": "Current Backlog Size",
      "detail": "Approximate number of unorganized tasks, projects, and open loops."
    },
    {
      "field": "Work & Life Contexts",
      "detail": "Typical environments/modes (e.g., @DeepFocus, @Calls, @Errands, @WaitingFor, @Home)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Consolidate Capture Inboxes",
      "actions": [
        "Limit capture to 1-2 frictionless entry points (one digital quick-capture shortcut, one physical notebook).",
        "Perform a 20-minute Mind Sweep to empty all lingering commitments, worries, and ideas into the inbox."
      ]
    },
    {
      "stepTitle": "Process & Clarify Using the GTD Decision Tree",
      "actions": [
        "For each item, decide if it is actionable; if not, Trash it, file to Reference, or move to Someday/Maybe.",
        "If actionable and >2 minutes, define the concrete Next Action (starting with a verb) and assign a Project if it takes >1 step."
      ]
    },
    {
      "stepTitle": "Organize Clean Lists and Contexts",
      "actions": [
        "Set up minimal core buckets: Calendar (hard dates/times only), Next Actions (by 3-5 contexts), Projects List, Waiting For, and Someday/Maybe.",
        "Declare 'Task Bankruptcy' on stale overdue tasks >60 days old by archiving them to Someday/Maybe."
      ]
    },
    {
      "stepTitle": "Design the 45-Minute Weekly Review Checklist",
      "actions": [
        "Break the review into three phases: Get Clear (empty inboxes), Get Current (review calendar & Next Actions/Waiting For), and Get Creative (review Projects & Someday/Maybe).",
        "Block a recurring protected 45-minute calendar slot (e.g., Friday 3:00 PM or Sunday afternoon)."
      ]
    },
    {
      "stepTitle": "Calibrate Daily Engagement",
      "actions": [
        "Establish a 5-minute morning scan of Calendar + 3 Must-Do Next Actions before opening email or chat.",
        "Filter Next Actions by current energy and available time window whenever finishing a task early."
      ]
    }
  ],
  "rules": [
    "Sacred Calendar Rule: Only time-specific appointments, day-specific actions, and day-specific info go on the calendar - never wish-list tasks.",
    "Two-Minute Rule: Do it now if <2 minutes; Delegate it (and log to Waiting For); or Defer it to Next Actions.",
    "Context Cap: Keep at most 5 active contexts so filtering takes <3 seconds."
  ],
  "pitfalls": [
    "Over-engineering tags, priorities, and color codes instead of actually processing inboxes.",
    "Leaving vague multi-step projects ('Launch podcast') on the daily Next Actions list, causing procrastination.",
    "Skipping the Weekly Review for 3 weeks and then abandoning the tool entirely.",
    "Using artificial due dates on every task, creating fake urgency and constant rescheduling."
  ],
  "checklist": [
    "Configured GTD list architecture tailored to the user's chosen tool.",
    "Guided Mind Sweep prompt list to clear mental backlog.",
    "Printable/bookmarkable 45-minute Weekly Review checklist.",
    "Daily 5-minute morning triage routine."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
