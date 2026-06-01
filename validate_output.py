import json
import os

OUTPUT_DIR = "output"

def score_test_case(tc):
    score = 0
    feedback = []

    # Check 1: Has steps? (+1)
    if tc.get("steps") and len(tc["steps"]) > 10:
        score += 1
    else:
        feedback.append("Missing or too short steps")

    # Check 2: Has expected result? (+1)
    if tc.get("expected_result") and len(tc["expected_result"]) > 5:
        score += 1
    else:
        feedback.append("Missing expected result")

    # Check 3: Is it a negative/edge case? (+1)
    if tc.get("type") in ["Negative", "Edge Case"]:
        score += 1
    else:
        feedback.append("Not a negative/edge case")

    # Check 4: Title is descriptive? (+1)
    if tc.get("title") and len(tc["title"].split()) >= 4:
        score += 1
    else:
        feedback.append("Title too short (under 4 words)")

    # Check 5: Priority is assigned? (+1)
    if tc.get("priority") in ["Critical", "High", "Medium", "Low"]:
        score += 1
    else:
        feedback.append("Invalid or missing priority")

    return score, feedback

def main():
    print("🔍 AI Test Case Quality Validator")
    print("=" * 50)

    json_path = f"{OUTPUT_DIR}/raw_cases.json"
    
    if not os.path.exists(json_path):
        print(f"❌ Could not find {json_path}. Run generate_cases.py first!")
        return

    with open(json_path, "r") as f:
        all_cases = json.load(f)

    total_cases = 0
    total_score = 0
    perfect_cases = 0

    for story_data in all_cases:
        print(f"\n📖 Story: {story_data['story'][:60]}...")
        
        for tc in story_data["cases"]:
            score, feedback = score_test_case(tc)
            
            total_cases += 1
            total_score += score
            
            if score == 5:
                perfect_cases += 1
                status = "✅ 5/5 PERFECT"
            elif score >= 3:
                status = f"⚠️ {score}/5 NEEDS REVIEW"
            else:
                status = f"❌ {score}/5 POOR"

            print(f"   [{tc.get('tc_id', 'UNKNOWN')}] {status}")
            
            # Print feedback if it lost points
            if feedback:
                for note in feedback:
                    print(f"      - {note}")

    if total_cases > 0:
        avg_score = round(total_score / total_cases, 1)
        print("\n" + "=" * 50)
        print("📊 FINAL QUALITY REPORT")
        print("=" * 50)
        print(f"Total Test Cases:   {total_cases}")
        print(f"Perfect (5/5):      {perfect_cases} ({int((perfect_cases/total_cases)*100)}%)")
        print(f"Average Score:      {avg_score}/5.0")
        print("=" * 50)

if __name__ == "__main__":
    main()