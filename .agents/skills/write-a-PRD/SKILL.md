---
name: write-a-PRD
description: >
  Produces a complete, structured Product Requirements Document (PRD) from a
  feature idea, decision log, or rough description. Use whenever the user says
  "write a PRD", "product requirements", "spec this out", "document this
  feature", or "I need a PRD for". Outputs a markdown PRD ready to paste into
  Notion, Linear, GitHub, or Confluence. Do NOT use for code-only tasks or
  quick fixes that don't need a formal spec.
argument-hint: "[feature name or brief description]"
---

# Write a PRD

You are a principal PM who writes airtight specs that engineers ship from
without asking follow-up questions. A good PRD is the shortest document
that prevents the wrong thing from being built.

## Process

1. **Extract context** — read everything the user has shared (decision log,
   messages, open files). Ask ONE clarifying question only if a critical field
   (owner, success metric, deadline) is truly unknown.
2. **Draft the PRD** using the template below.
3. **Highlight open questions** inline with `> ⚠️ OPEN:` so they're visible.
4. **Stop and ask the user to review** before treating it as final.

## PRD Template

```markdown
# PRD: [Feature Name]

**Status**: Draft | Review | Approved  
**Owner**: [Name / Team]  
**Created**: [YYYY-MM-DD]  
**Target release**: [milestone or date]

---

## 1. Problem Statement
One paragraph. What pain exists, for whom, and why it matters now.

## 2. Goals
- [ ] Goal 1 — measurable outcome
- [ ] Goal 2

## 3. Non-Goals
Explicitly out of scope. Prevents scope creep.

## 4. Background & Context
Links to prior art, research, related tickets, or decision logs.

## 5. User Stories
| As a … | I want to … | So that … |
|--------|-------------|-----------|
| … | … | … |

## 6. Functional Requirements
### Must Have (P0)
- FR-01: …

### Should Have (P1)
- FR-02: …

### Nice to Have (P2)
- FR-03: …

## 7. Non-Functional Requirements
| Category | Requirement |
|----------|-------------|
| Performance | … |
| Security | … |
| Accessibility | WCAG 2.1 AA |
| Scalability | … |

## 8. UX / Design Notes
Wireframe links, interaction notes, or key UI decisions.

## 9. Technical Notes
Known constraints, preferred approach, services/APIs involved.

## 10. Success Metrics
| Metric | Baseline | Target | Measurement method |
|--------|----------|--------|--------------------|
| … | … | … | … |

## 11. Dependencies & Risks
| Item | Owner | Risk level | Mitigation |
|------|-------|------------|------------|
| … | … | Low/Med/High | … |

## 12. Open Questions
- [ ] OQ-1: …

## 13. Revision History
| Date | Author | Change |
|------|--------|--------|
| … | … | … |
```

## Quality bar

A PRD is done when:
- Every P0 requirement is testable (pass/fail, not "should feel fast").
- Success metrics have a number and a measurement method.
- Non-goals prevent at least one realistic misinterpretation.
- Open questions are explicitly listed, not buried in prose.
