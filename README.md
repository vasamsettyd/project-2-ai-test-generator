# 🤖 AI Test Case Generator

A QA automation tool that automatically generates structured test cases from user stories using Python and the Anthropic Claude AI API.

This project demonstrates how to use Generative AI to accelerate test design while maintaining strict quality control through an automated validation scoring system.

## 🌟 Key Features
- **Auto-Generation:** Reads user stories and generates 4-10 test cases per story.
- **Structured Output:** Enforces JSON responses from the LLM for reliable parsing.
- **Multi-Format Export:** Saves test cases in both Markdown and colour-coded Excel formats.
- **Quality Validator:** Automatically grades every generated test case on a 1-5 scale to ensure high standards.

## 📁 Project Structure
```text
project-2-ai-test-generator/
├── .env                  ← API key (never committed)
├── requirements.txt      ← Dependencies
├── user_stories.txt      ← Input: 7 real Dizzy Bot user stories
├── generate_cases.py     ← Calls Claude API, exports MD + Excel
├── validate_output.py    ← Quality scoring system
├── output/
│   ├── test_cases.md     ← Generated cases in Markdown
│   ├── test_cases.xlsx   ← Colour-coded Excel report
│   └── raw_cases.json    ← Raw JSON from Claude
└── README.md
```

## 📊 Why Build This? (Manual vs AI)

| Metric | Manual QA | This AI Tool |
|--------|-----------|--------------|
| **Time to write tests** | 2-3 hours | ~60 seconds |
| **Cases generated** | ~8-10 | 50+ |
| **Negative cases** | Depends on tester | Always enforced |
| **Edge cases** | Often missed | Always enforced |
| **Human review needed?** | Yes | Yes (See limitations) |

## ⚠️ Known Limitations
**AI-generated test cases are a starting point, not a replacement for human review.** 
The tool enforces structure and test coverage, but it cannot verify business logic or domain knowledge. All generated cases scoring below 5/5 should be reviewed by a QA engineer before use.

## ⚙️ How It Works

### The 5-Point Validation System
Every generated test case is passed through a deterministic Python validator that assigns a score based on:
1. Are there detailed steps? (+1)
2. Is there a clear expected result? (+1)
3. Is it a negative or edge case? (+1)
4. Is the title descriptive (4+ words)? (+1)
5. Is a priority assigned? (+1)

## 🚀 How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Add your API key to a .env file
# ANTHROPIC_API_KEY=sk-ant-...

# 3. Generate Test Cases
python3 generate_cases.py

# 4. Validate Quality Score
python3 validate_output.py
```

## 🎯 Interview Talking Points
- "I treated Claude's output as a system under test and built a quality gate on top of it"
- "I enforced structured JSON responses to make AI output reliably parseable"
- "The validator catches gaps a human might miss — missing edge cases, vague titles, no expected result"
- "AI-generated cases are a starting point — human review is still required for business logic"
