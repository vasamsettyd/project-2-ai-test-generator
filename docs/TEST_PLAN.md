# 📋 Test Plan: AI Test Case Generator

## 1. Objective
Build an automated tool to generate comprehensive test cases (Positive, Negative, and Edge Cases) from raw user stories using the Anthropic Claude API.

## 2. Scope
- Input: Array of user stories (both well-defined and vague).
- Output: Structured JSON, Markdown, and Excel test cases.
- Validation: An automated Python script to score test cases on a 5-point quality scale.

## 3. Risks & Mitigations
| Risk | Mitigation |
|------|------------|
| LLM Hallucination | Enforce strict JSON output format via prompt engineering. |
| Missing Edge Cases | Explicitly command the LLM to include at least 1 negative and 1 edge case per story. |
| Low Quality Tests | Built a deterministic Python validator to score every generated test case. Any score below 5/5 flags the test for manual QA review. |

## 4. Exit Criteria
- Tool successfully reads user stories from a text file.
- Generates at least 4 test cases per story.
- Successfully exports to Markdown and Excel.
- Automated validator runs and outputs a score report.
