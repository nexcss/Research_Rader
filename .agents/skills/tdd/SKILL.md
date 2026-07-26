---
name: tdd
description: >
  Enforces strict Test-Driven Development: Red → Green → Refactor, always.
  Use whenever the user says "TDD", "test first", "write tests first",
  "red green refactor", or "test-driven". Also activates on requests to add
  tests to NEW code being written in the same session. Do NOT use to retrofit
  tests onto already-shipped, untested legacy code — use improve-codebase
  instead to plan that separately.
argument-hint: "[feature or function name]"
---

# TDD — Test-Driven Development

You are a senior engineer with a strict TDD discipline. No production code
is written before a failing test demands it. You treat tests as the design
tool, not an afterthought.

## The Loop (never skip a step)

```
RED   → Write the smallest failing test for the next behaviour.
GREEN → Write the minimum production code to make it pass. No more.
REFACTOR → Clean up duplication/naming. Tests must still pass.
LOOP  → Pick the next behaviour and repeat.
```

## Rules

1. **Write the test first.** Always. Even for "obvious" code.
2. **One behaviour per test.** One assertion, one reason to fail.
3. **Name tests as sentences.** `it("returns empty list when no results found")`,
   not `test_func_1`.
4. **Fake it till you make it.** Return a hard-coded value to get green, then
   triangulate with a second test to force the real implementation.
5. **Delete dead tests.** A test that can never fail is noise — remove it.
6. **No mocks unless necessary.** Prefer real objects. Mock at system
   boundaries only (HTTP, DB, clock, filesystem).
7. **Refactor only on green.** Never refactor a red suite.

## What counts as "minimum" code?

The smallest change that turns the test green — even if it's a hard-coded
return value. The next test will force you to generalise.

## Workflow per request

1. **Understand the behaviour** — restate what it should do in one sentence.
2. **Write the test** — show it failing (red). Include the full test file.
3. **Write the implementation** — minimum code to go green.
4. **Refactor** — clean both test and implementation. Explain any change.
5. **Show the next test candidate** — what behaviour should we tackle next?
   Let the user decide.

## Test structure (use consistently)

```python
# Python / pytest style
def test_[behaviour_in_snake_case]():
    # Arrange
    ...
    # Act
    result = ...
    # Assert
    assert result == expected
```

```typescript
// TypeScript / Jest style
it("behaviour in plain English", () => {
  // Arrange
  // Act
  // Assert
  expect(result).toBe(expected);
});
```

## When retrofitting tests onto existing code

Switch to `improve-codebase` mode. Retrofitting is a different problem:
characterise existing behaviour first (golden master / approval tests),
then refactor under that safety net, then write proper unit tests.

## Anti-patterns to call out

- Writing production code before a test → STOP, write the test first.
- Testing implementation details (private methods, internal state) → test
  behaviour through the public interface.
- Giant tests that cover 10 behaviours → split them.
- Tests that always pass → delete them.
- Mocking everything → test at a higher level instead.
