# Implementing Getting Things Done (GTD) Capture and Weekly Reviews (Triển khai hệ thống Getting Things Done (GTD) và tổng kết tuần)

> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-gtd-weekly-review-system` | **License:** MIT

- **EN:** Designs a practical, tool-agnostic Getting Things Done (GTD) workflow featuring frictionless capture, next-action processing, and a reliable 45-minute Weekly Review.
- **VI:** **Triển khai hệ thống Getting Things Done (GTD) và tổng kết tuần** - Thiết kế quy trình GTD thực tế không phụ thuộc công cụ với bước ghi nhận không ma sát, xử lý hành động tiếp theo và nghi thức Weekly Review 45 phút tin cậy.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Implementing Getting Things Done (GTD) Capture and Weekly Reviews** (**Triển khai hệ thống Getting Things Done (GTD) và tổng kết tuần**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Feeling overwhelmed by scattered sticky notes, open browser tabs, Slack messages, and mental loops.
- Setting up a clean GTD system in Todoist, Notion, Things, OmniFocus, or plain markdown.
- Rebuilding trust in an existing task list that has become bloated with stale, overdue items.
- Establishing a consistent Weekly Review ritual to keep projects aligned with commitments.

**Sample Prompts (EN / VI):**
- *"Use `pro-gtd-weekly-review-system` to execute Implementing Getting Things Done (GTD) Capture and Weekly Reviews for my current project."*
- *"Áp dụng skill `pro-gtd-weekly-review-system` (Triển khai hệ thống Getting Things Done (GTD) và tổng kết tuần) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Implementing Getting Things Done (GTD) Capture and Weekly Reviews."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Mind Like Water: Your brain is for having ideas, not holding them; capture 100% of open loops externally.
- Next Physical Action: Never put 'Taxes' or 'Website' on an action list; define the exact next visible physical step.
- Two-Minute Rule: If an incoming item takes under 2 minutes to finish, execute it immediately rather than tracking it.
- System Trust Requires Maintenance: Without a Weekly Review, any productivity system decays into a guilt list.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Preferred Tooling** | Task manager, notes app, and calendar currently in use (or willingness to use simple tools). |
| **Active Inboxes** | All places where commitments arrive (email, Slack/Teams, physical mail, notes, voice memos). |
| **Current Backlog Size** | Approximate number of unorganized tasks, projects, and open loops. |
| **Work & Life Contexts** | Typical environments/modes (e.g., @DeepFocus, @Calls, @Errands, @WaitingFor, @Home). |

**Sample JSON Payload (`input.json`):**
```json
{
  "Preferred Tooling": "<Task manager, notes app, and calendar currently >",
  "Active Inboxes": "<All places where commitments arrive (email, Slac>",
  "Current Backlog Size": "<Approximate number of unorganized tasks, project>",
  "Work & Life Contexts": "<Typical environments/modes (e.g., @DeepFocus, @C>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Consolidate Capture Inboxes
  - Limit capture to 1-2 frictionless entry points (one digital quick-capture shortcut, one physical notebook).
  - Perform a 20-minute Mind Sweep to empty all lingering commitments, worries, and ideas into the inbox.

### Step 2: Process & Clarify Using the GTD Decision Tree
  - For each item, decide if it is actionable; if not, Trash it, file to Reference, or move to Someday/Maybe.
  - If actionable and >2 minutes, define the concrete Next Action (starting with a verb) and assign a Project if it takes >1 step.

### Step 3: Organize Clean Lists and Contexts
  - Set up minimal core buckets: Calendar (hard dates/times only), Next Actions (by 3-5 contexts), Projects List, Waiting For, and Someday/Maybe.
  - Declare 'Task Bankruptcy' on stale overdue tasks >60 days old by archiving them to Someday/Maybe.

### Step 4: Design the 45-Minute Weekly Review Checklist
  - Break the review into three phases: Get Clear (empty inboxes), Get Current (review calendar & Next Actions/Waiting For), and Get Creative (review Projects & Someday/Maybe).
  - Block a recurring protected 45-minute calendar slot (e.g., Friday 3:00 PM or Sunday afternoon).

### Step 5: Calibrate Daily Engagement
  - Establish a 5-minute morning scan of Calendar + 3 Must-Do Next Actions before opening email or chat.
  - Filter Next Actions by current energy and available time window whenever finishing a task early.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Sacred Calendar Rule: Only time-specific appointments, day-specific actions, and day-specific info go on the calendar - never wish-list tasks.
- Two-Minute Rule: Do it now if <2 minutes; Delegate it (and log to Waiting For); or Defer it to Next Actions.
- Context Cap: Keep at most 5 active contexts so filtering takes <3 seconds.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Over-engineering tags, priorities, and color codes instead of actually processing inboxes.
- [!] Leaving vague multi-step projects ('Launch podcast') on the daily Next Actions list, causing procrastination.
- [!] Skipping the Weekly Review for 3 weeks and then abandoning the tool entirely.
- [!] Using artificial due dates on every task, creating fake urgency and constant rescheduling.

### Verification Checklist
- [ ] Configured GTD list architecture tailored to the user's chosen tool.
- [ ] Guided Mind Sweep prompt list to clear mental backlog.
- [ ] Printable/bookmarkable 45-minute Weekly Review checklist.
- [ ] Daily 5-minute morning triage routine.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pro-gtd-weekly-review-system.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pro-gtd-weekly-review-system` (Windows) or `~/.gemini/config/plugins/pro-gtd-weekly-review-system` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pro-gtd-weekly-review-system/` into `.agents/skills/pro-gtd-weekly-review-system` or `.claude/skills/pro-gtd-weekly-review-system`.

### Repository Layout / Cấu trúc tệp
```text
pro-gtd-weekly-review-system/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pro-gtd-weekly-review-system/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
