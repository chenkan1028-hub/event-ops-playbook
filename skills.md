# Skills

## 目的

该文档用于记录仓库中可复用的“技能”（skills）或模块化指南片段，便于在 README、文档页面或自动化脚本中引用与复用。

## 受众

- 项目维护者：在文档或演示中复用技能模板。
- 贡献者：新增或改进技能时遵循统一格式。
- 使用者：查找能直接复用的操作步骤或模板。

## 结构建议

已移除示例模板部分。每个 skill 建议包含：名称、简短描述、适用场景、步骤或示例、输出/交付物及参考链接，保持简洁且可复用。

## 贡献指南

- 请在新增 skill 时采用统一结构（见上）。
- 对于复杂技能，请提供 3–6 步的简短示例，并在必要时附上可执行模板或示例文件。
- 提交 PR 时在描述中注明该 skill 的用途、验证方法与预期输出。

## 待办

- [ ] 将若干现有模板拆分并迁移到 `skills.md`。
- [ ] 在 `README.md` 添加 skills 快速链接。
## 快速链接（模板）

- [活动需求简报（Event Brief）](assets/templates/pre-event/event-brief.md)
- [活动执行手册 / Run of Show](assets/templates/on-site/run-of-show.md)
- [活动复盘模板（Post-event Review）](assets/templates/post-event/post-event-review.md)
---
name: event-ops-playbook
description: Plan, coordinate, deliver, and review professional events with reusable workflows, checklists, and templates. Use for conferences, branded forums, executive roundtables, closed-door meetings, workshops, training programs, government or institutional meetings, company visits, research tours, roadshows, investor matchmaking, signing ceremonies, policy briefings, and ecosystem events; especially when creating an event brief, reverse timeline, responsibility matrix, invitation or registration plan, guest and speaker coordination pack, run of show, venue and materials checklist, risk register, meeting minutes, event report, follow-up tracker, or post-event retrospective.
---

# EventOps Playbook

Turn event coordination from scattered tasks into an outcome-led, executable operating system. Cover the full lifecycle from initiation through follow-up, while adapting the level of detail to the event's scale, risk, and maturity.

## Apply the operating principles

- Start with outcomes. Define what the event must produce, not only what will happen.
- Make ownership visible. Give every action an owner, deadline, status, dependency, and acceptance condition.
- Design for execution. Make plans usable by the people working on site under time pressure.
- Prepare for change. Provide fallback options for speakers, venues, equipment, timing, attendance, weather, and communications.
- Capture value. Record decisions, requests, commitments, leads, questions, and reusable knowledge.
- Close the loop. Convert event outputs into follow-up actions, accountable owners, deadlines, and lessons for the next event.

## Establish the source of truth

1. Inspect the user's files, messages, and supplied links before drafting.
2. If `assets/` contains a relevant template, copy and adapt it instead of recreating the document.
3. If `references/` contains guidance for the event type or deliverable, read only the relevant file.
4. Separate inputs into `Confirmed`, `Assumed`, and `To be confirmed`.
5. Never invent guest names, titles, contact details, dates, venues, budgets, attendance figures, approvals, suppliers, commitments, or event results.
6. Preserve the user's facts when improving wording. Surface conflicts instead of silently choosing one version.

## Run the workflow

### 1. Diagnose the request

Identify:

- objective and intended outcomes;
- audience, scale, format, language, and accessibility needs;
- date, time zone, duration, venue, and online components;
- organizer, decision maker, working team, partners, and approval chain;
- budget boundary, procurement constraints, publicity level, privacy needs, and safety risks;
- required deliverables and their users.

Ask only questions that block safe or useful work. When information is incomplete but work can continue, mark it `TBC` and state the working assumption.

### 2. Define the event brief

Create a one-page brief before detailed planning. Include:

- background and purpose;
- primary audience and participant value;
- intended outputs and measurable success criteria;
- format and high-level agenda;
- scope, exclusions, constraints, and dependencies;
- governance, decision rights, and approval checkpoints;
- top risks and immediate next decisions.

Do not proceed from a vague request directly to a detailed agenda without making the objective and outputs explicit.

### 3. Build the execution system

Work backward from the event date. Scale milestones to the available lead time rather than assuming a fixed four-week schedule.

Create the smallest useful set of control documents:

| Situation | Produce |
| --- | --- |
| Early concept | Event brief, open-question list, success measures |
| Approved planning | Reverse timeline, responsibility matrix, budget tracker, risk register |
| Guest-facing preparation | Invitation plan, registration tracker, guest or speaker brief, communications calendar |
| Final production | Master plan, run of show, contact sheet, venue/equipment/signage/materials checklist, contingency plan |
| Live delivery | Command sheet, check-in plan, issue log, decision and commitment log |
| Post-event | Minutes or event report, outcomes list, follow-up tracker, content archive, retrospective |

For every task, include `workstream`, `task`, `owner`, `deadline`, `dependency`, `status`, and `definition of done`.

### 4. Prepare the live run of show

Build a minute-level run of show for all operationally meaningful transitions. Include:

- start and end time;
- program action and participant experience;
- front-stage role and backstage owner;
- location or room;
- required material, file, cue, and equipment;
- readiness check;
- fallback action and escalation contact.

Cover arrival, registration, VIP reception, speaker holding, stage transitions, timekeeping, photography, media, catering, breaks, signing or ceremonial moments, departures, teardown, and handover when relevant.

Distinguish the public agenda from the internal run of show. Do not expose backstage notes or private contact information in participant-facing materials.

### 5. Control risks and quality

Maintain a risk register with `risk`, `trigger`, `probability`, `impact`, `preventive action`, `fallback`, `owner`, and `decision deadline`.

Check at least:

- objectives, agenda, speakers, moderators, and protocol;
- guest data, consent, photography, media, confidentiality, and document access;
- venue capacity, accessibility, security, weather, transport, power, network, AV, and backup files;
- contracts, procurement, invoices, budget authority, gifts, catering, insurance, and organizational approvals;
- signage, name badges, seating, presentation versions, translations, livestream, recording, and data retention;
- public claims, partner logos, leadership titles, dates, numbers, and external messaging.

Use absolute dates and an explicit time zone. Add version number, owner, and last-updated time to live operational documents.

### 6. Deliver and capture outcomes

During the event, maintain one operational source of truth. Log deviations, decisions, unresolved issues, participant requests, commitments, leads, and follow-up needs without disrupting delivery.

After the event:

1. Separate verified outcomes from observations and future possibilities.
2. Assign each follow-up an owner and deadline.
3. Record evidence for success measures.
4. Document what worked, what failed, the root cause, and the change to make next time.
5. Remove or restrict sensitive participant and commercial information before archiving or sharing.

## Apply institutional and compliance guardrails

- Follow the organizer's approval, procurement, branding, privacy, safety, and external-communications rules.
- Do not promise attendance, media reach, financing, partnerships, approvals, subsidies, policy outcomes, or commercial results unless an authorized source explicitly confirms them.
- For innovation-enterprise cultivation or policy-service activities, keep the enterprise as the filing主体. Describe institution-side work as policy interpretation, diagnosis, compliance guidance, material-format suggestions, progress reminders, and cultivation support. Do not imply agency filing, guaranteed approval, guaranteed subsidy, or influence over review results.
- When this boundary must appear in Chinese outward-facing material, use: `企业自主申报、机构合规辅导、结果以主管部门审核为准`.
- Mark drafts that still require legal, compliance, leadership, partner, or government review.

## Format the deliverables

- Lead with the decision, outcome, or action required.
- Prefer compact tables for timelines, ownership, risks, guest coordination, materials, and follow-up.
- Keep participant-facing documents clear and minimal; keep operator-facing documents explicit and redundant where failure would be costly.
- Use the user's requested language. For bilingual materials, verify names, titles, dates, numbers, and terminology across both versions.
- Add a concise `TBC / Decisions needed` section when unresolved items remain.
- End operational plans with the next checkpoint, its owner, and its deadline.

## Improve the playbook safely

When a real event reveals a reusable improvement:

1. Generalize the lesson instead of copying organization-specific content.
2. Remove personal, confidential, commercial, security-sensitive, and unpublished information.
3. Preserve the original template and propose a clearly named new version when the change could break existing usage.
4. Explain the applicable event type, lifecycle stage, required inputs, and known limitations.
5. Do not contribute third-party material unless its license permits redistribution.

Treat templates as starting points, not substitutes for judgment. Verify every event-specific fact and obtain the required approvals before use.
