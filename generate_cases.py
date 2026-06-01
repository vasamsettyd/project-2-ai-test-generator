import os
import json
from dotenv import load_dotenv
import anthropic
load_dotenv()
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
MODEL_NAME = "claude-sonnet-4-6"
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True) 

def read_user_stories(filepath):
    stories = []
    with open(filepath, 'r') as file:
        for line in file:
            line = line.strip()
            if line :
                stories.append(line)
        return stories

def generate_test_cases(story):
    prompt = f"""You are a senior QA engineer. Generate test cases for this user story:

{story}

Reply ONLY with a JSON array. No explanation, no extra text. Use exactly this format:
[
  {{
    "tc_id": "TC-001",
    "title": "Descriptive title of the test",
    "type": "Positive/Negative/Edge Case",
    "priority": "Critical/High/Medium/Low",
    "preconditions": "What must be true before this test",
    "steps": "Step 1: Do this. Step 2: Do that.",
    "expected_result": "What should happen"
  }}
]
Generate at least 4 test cases. Always include at least one Negative and one Edge Case."""

    response = client.messages.create(
        model=MODEL_NAME,
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.content[0].text.strip()

    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    return json.loads(raw)

def save_to_markdown(all_cases, filepath):
    with open(filepath, "w") as f:
        f.write("# 🧪 AI-Generated Test Cases — Dizzy Bot\n\n")
        for story_data in all_cases:
            f.write(f"## {story_data['story']}\n\n")
            for tc in story_data["cases"]:
                f.write(f"### {tc['tc_id']}: {tc['title']}\n")
                f.write(f"- **Type:** {tc['type']}\n")
                f.write(f"- **Priority:** {tc['priority']}\n")
                f.write(f"- **Pre-conditions:** {tc['preconditions']}\n")
                f.write(f"- **Steps:** {tc['steps']}\n")
                f.write(f"- **Expected Result:** {tc['expected_result']}\n\n")
    print(f"✅ Markdown saved → {filepath}")


def save_to_excel(all_cases, filepath):
    import openpyxl
    from openpyxl.styles import PatternFill, Font, Alignment

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Generated Test Cases"

    headers = ["Story", "TC-ID", "Title", "Type",
               "Priority", "Pre-conditions", "Steps", "Expected Result"]

    header_fill = PatternFill("solid", fgColor="1F3864")
    header_font = Font(bold=True, color="FFFFFF", size=11)

    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center",
                                   wrap_text=True)

    PRIORITY_COLORS = {
        "Critical": "FADBD8",
        "High":     "FAE5D3",
        "Medium":   "FFF9C4",
        "Low":      "D5F5E3"
    }

    row = 2
    for story_data in all_cases:
        for tc in story_data["cases"]:
            values = [
                story_data["story"][:60],
                tc.get("tc_id", ""),
                tc.get("title", ""),
                tc.get("type", ""),
                tc.get("priority", ""),
                tc.get("preconditions", ""),
                tc.get("steps", ""),
                tc.get("expected_result", "")
            ]
            for col, val in enumerate(values, 1):
                cell = ws.cell(row=row, column=col, value=val)
                cell.alignment = Alignment(wrap_text=True,
                                           vertical="center")
                priority = tc.get("priority", "")
                if priority in PRIORITY_COLORS:
                    cell.fill = PatternFill(
                        "solid",
                        fgColor=PRIORITY_COLORS[priority]
                    )
            ws.row_dimensions[row].height = 60
            row += 1

    col_widths = [30, 10, 30, 15, 12, 30, 40, 35]
    for i, width in enumerate(col_widths, 1):
        ws.column_dimensions[
            openpyxl.utils.get_column_letter(i)
        ].width = width

    ws.freeze_panes = "A2"
    wb.save(filepath)
    print(f"✅ Excel saved → {filepath}")


def main():
    print("🚀 AI Test Case Generator — Dizzy Bot")
    print("=" * 50)

    stories = read_user_stories("user_stories.txt")
    print(f"📖 Loaded {len(stories)} user stories\n")

    all_cases = []

    for i, story in enumerate(stories, 1):
        print(f"🤖 [{i}/{len(stories)}] Generating cases for:")
        print(f"   {story[:70]}...")
        try:
            cases = generate_test_cases(story)
            all_cases.append({"story": story, "cases": cases})
            print(f"   ✅ Generated {len(cases)} test cases\n")
        except Exception as e:
            print(f"   ❌ Failed: {e}\n")
            all_cases.append({"story": story, "cases": []})

    save_to_markdown(all_cases, f"{OUTPUT_DIR}/test_cases.md")
    save_to_excel(all_cases,    f"{OUTPUT_DIR}/test_cases.xlsx")
    with open(f"{OUTPUT_DIR}/raw_cases.json", "w") as f:
        json.dump(all_cases, f, indent=2)
   
    print("\n" + "=" * 50)
    print("🎉 Done! Check your output/ folder.")
    print("=" * 50)


if __name__ == "__main__":
    main()