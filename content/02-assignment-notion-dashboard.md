---
title: Client Dashboard in Notion + Google Drive Structure
slug: notion-client-dashboard
cls: 2
kind: Assignment
skill: Systems & organisation
tools: [Notion, Google Drive, Google Docs]
brief: Build one Notion dashboard where a client can see all of their VA's work, plus an organised Google Drive folder for their files.
made: A Notion dashboard with Tasks (a database with status and due dates), a daily SOP checklist, meeting notes and a Files hub, plus a 7-folder Drive structure with naming rules.
---

The idea: Sarah should never have to ask "where is that?" or "what's the status?". Everything I'm working on, how I work, what we agreed in meetings and where every file lives is on one page.

## Dashboard layout

| Section | What it holds | Notion block |
|---|---|---|
| ✅ **Tasks** | Every piece of VA work, with status, priority and due date | Database (table view, plus a board view grouped by Status) |
| 📘 **SOP** | My daily routine as a checklist, plus the "never without approval" rules | To-do list + callout |
| 📝 **Meeting Notes** | Weekly check-ins: agenda, decisions, action items | Toggle per meeting + a reusable template |
| 📁 **Files** | Links to every Drive folder and the naming rule | Table of links |

## Tasks database

Properties: **Task** (title) · **Status** (Not started / In progress / Waiting on Sarah / Done) · **Priority** (P1 / P2 / P3) · **Due date** · **Area** (Inbox, Calendar, Content, Admin) · **Notes**.

Views: *Table* sorted by due date, *Board* grouped by Status, and *This week* filtered to due dates within 7 days and Status not Done.

| Task | Status | Priority | Due | Area |
|---|---|---|---|---|
| Set up inbox labels and filters | Done | P1 | 2 Dec | Inbox |
| Write 3 approved reply templates | Done | P2 | 3 Dec | Inbox |
| Daily inbox report to Sarah | In progress | P1 | Daily | Inbox |
| Update booking page availability | Not started | P2 | 9 Dec | Calendar |
| Approve Q1 package pricing | Waiting on Sarah | P2 | 10 Dec | Admin |
| Draft December newsletter | Not started | P2 | 12 Dec | Content |
| Schedule January content (30 days) | In progress | P2 | 20 Dec | Content |
| Send December invoices | Not started | P1 | 31 Dec | Admin |

## SOP: daily VA routine

**Morning (9:00 AM)**

- [ ] Scan the inbox: new, unread, flagged and overdue threads
- [ ] Label every new email: P1 Urgent / P2 Action Today / P3 Routine / Waiting
- [ ] Acknowledge any P1 within 1 hour and message Sarah on Slack
- [ ] Check today's calendar: meeting links, time zones and prep documents
- [ ] Move today's tasks to *In progress*

**Midday (1:00 PM)**

- [ ] Second inbox check; reply to P2 emails using approved templates
- [ ] Send follow-ups due today
- [ ] Check scheduled social posts went out

**End of day (4:30 PM)**

- [ ] Final inbox check: no P1 or P2 left unanswered
- [ ] Log meeting notes and action items
- [ ] File new documents in Drive using the naming rule
- [ ] Send Sarah the daily report: new, replied, waiting, tomorrow's priorities
- [ ] Mark finished tasks *Done*

> ⚠️ **Never without Sarah's approval:** refunds, discounts, contract changes, new commitments, or sharing files outside the company.

## Meeting notes

**Weekly check-in · Monday 8 Dec, 10:00 AM** · Sarah Mitchell, Zihad Chowdhury

- **Agenda:** last week's wins and blockers · inbox: anything to add to the FAQ · next week's client sessions · approve next week's posts
- **Decisions:** new-inquiry template approved as v1.1 · discovery calls move to Tuesday and Thursday afternoons
- **Action items:** Zihad: update booking availability (Tue 9 Dec) · Zihad: draft December newsletter (Fri 12 Dec) · Sarah: approve Q1 pricing (Wed 10 Dec)

Each meeting follows the same template (date, attendees, agenda, decisions, action items with owner and due date), so action items can be copied straight into Tasks.

## Google Drive structure

```
Apex Growth Studio – Client Files/
├── 00_README – Folder Guide & Naming Rules
├── 01_Admin                 contracts, invoices, access log
├── 02_Inbox-Communication   templates, daily inbox reports, FAQ
├── 03_Calendar-Meetings     agendas, meeting notes
├── 04_Marketing-Social      content calendar, designs, ad copy
├── 05_Projects              one subfolder per project: YYYY-MM_ProjectName
├── 06_SOPs                  procedures
└── 99_Archive               old versions – move here, never delete
```

### Naming rules

1. **Pattern:** `YYYY-MM-DD_Client_DocumentType_Version`, for example `2026-12-05_ApexGrowth_DailyInboxReport_v01`. Dates first, so files sort by time.
2. **No spaces:** CamelCase inside each part, underscores between parts.
3. **Versions:** `v01`, `v02` for drafts and `v1.0` once approved. Never "final" or "final2".
4. **Ongoing documents** (SOPs, trackers) skip the date: `ApexGrowth_SOP_InboxManagement_v1.2`.
5. **Old versions** move to `99_Archive`, so only the current version sits in the working folder.

**Access:** Sarah has full access. The VA can edit this folder only, with contracts and invoices view-only. Sharing outside the company needs Sarah's approval.
