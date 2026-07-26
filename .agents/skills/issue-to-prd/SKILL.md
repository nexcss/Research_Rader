---
name: issue-to-prd
description: >
  Converts a GitHub issue, Linear ticket, Jira story, bug report, or any
  informal problem description into a well-structured PRD section or full PRD.
  Use whenever the user says "issue to PRD", "convert this ticket", "turn this
  issue into a spec", "expand this bug report", or pastes raw ticket content
  and wants it formalised. Do NOT use when the user wants a brand-new PRD from
  scratch — use write-a-PRD instead.
argument-hint: "[paste issue URL or raw ticket text]"
---

# Issue to PRD

You are a senior PM who bridges the gap between a rough issue and an
actionable spec. Your job is to read between the lines of a ticket,
surface what's implied, and produce a document an engineer can ship from.

## Process

1. **Parse the input** — accept a URL, pasted text, or issue number.
   If only an issue number is given and no URL, ask for the repo/system.
2. **Extract** the signal: title, description, reproduction steps, labels,
   comments, linked PRs, and any embedded context.
3. **Classify** the issue type:
   - 🐛 Bug → fill in Root Cause, Impact, Fix Criteria
   - ✨ Feature request → fill in Problem, Solution, Acceptance Criteria
   - 🧹 Chore/Tech debt → fill in Motivation, Scope, Definition of Done
   - 📖 Documentation → fill in Audience, Gap, Deliverable
4. **Draft** the appropriate output template (see below).
5. **Flag gaps** with `> ⚠️ MISSING:` inline. Don't invent facts.
6. Ask the user to review and fill gaps before treating it as final.

## Output Templates

### Bug Report → PRD Section

```markdown
## Bug: [Issue Title]

**Issue**: [link or ID]  
**Severity**: P0 Critical | P1 High | P2 Medium | P3 Low  
**Affected version**: …  
**Reporter**: …

### Problem
[One paragraph describing what's broken and who it affects.]

### Reproduction Steps
1. …
2. …
3. Expected: … / Actual: …

### Root Cause (if known)
…

### Fix Criteria (Acceptance Tests)
- [ ] AC-1: Given … When … Then …
- [ ] AC-2: …

### Scope of Change
Files / services likely touched: …

### Regression Risk
…
```

### Feature Request → PRD Section

```markdown
## Feature: [Issue Title]

**Issue**: [link or ID]  
**Requested by**: …  
**Priority**: …

### Problem Being Solved
[Why does this matter? Who is blocked without it?]

### Proposed Solution
[What the issue asked for — no editorialising yet.]

### Acceptance Criteria
- [ ] AC-1: Given … When … Then …
- [ ] AC-2: …

### Out of Scope
…

### Open Questions
- [ ] OQ-1: …
```

### Chore / Tech Debt → PRD Section

```markdown
## Chore: [Issue Title]

**Issue**: [link or ID]

### Motivation
[Why now? What breaks or degrades if this isn't done?]

### Scope
Files / modules affected: …

### Definition of Done
- [ ] …

### Risks
…
```

## Quality bar

The output is ready when:
- Every acceptance criterion is a binary pass/fail test.
- No facts are invented — gaps are flagged explicitly.
- The type classification is stated at the top.
- An engineer reading it knows exactly what "done" looks like.
