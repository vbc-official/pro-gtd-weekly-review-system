#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="482"
SKILL_SLUG="pro-gtd-weekly-review-system"
REPO_URL="https://github.com/vbc-official/pro-gtd-weekly-review-system.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Preferred Tooling" "Task manager, notes app, and calendar currently in use (or willingness to use simple tools)."
  printf '  - %s: %s\n' "Active Inboxes" "All places where commitments arrive (email, Slack/Teams, physical mail, notes, voice memos)."
  printf '  - %s: %s\n' "Current Backlog Size" "Approximate number of unorganized tasks, projects, and open loops."
  printf '  - %s: %s\n' "Work & Life Contexts" "Typical environments/modes (e.g., @DeepFocus, @Calls, @Errands, @WaitingFor, @Home)."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Configured GTD list architecture tailored to the user's chosen tool."
  printf '%s\n' "2. [ ] Guided Mind Sweep prompt list to clear mental backlog."
  printf '%s\n' "3. [ ] Printable/bookmarkable 45-minute Weekly Review checklist."
  printf '%s\n' "4. [ ] Daily 5-minute morning triage routine."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
