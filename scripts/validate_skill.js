#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
