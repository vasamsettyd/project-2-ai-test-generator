# My QA Automation Journey: Building an AI Test Case Generator

## What is this project and why did I build it?
As a QA Engineer, one of the biggest bottlenecks in software development is the time it takes to manually read user stories and write detailed test cases. If a developer builds a feature, QA has to sit down and write "Step 1, Step 2, Expected Result" over and over again. It takes hours.

I wanted to prove that I know how to solve real engineering bottlenecks using modern AI. 

So, I built a tool that takes a raw user story (like "As a user, I want to login") and automatically generates dozens of structured test cases in seconds. 

But I didn't stop there. **I know that you cannot blindly trust AI.** AI hallucinates. So the most important part of my project is the **Quality Validator**. I wrote a deterministic Python script that reads the AI's output and grades every single test case on a strict 1-5 scale. If the AI forgets to include test steps, or forgets to test for negative/edge cases, my validator catches it and flags it for human review.

**What I am showing to interviewers:**
1. I know how to automate tedious QA tasks.
2. I know how to work with LLMs (Claude API) and prompt engineering.
3. I know how to enforce quality and structure over unpredictable systems (by forcing JSON output and writing a custom validator).

---

## Step-by-Step: How I built it

### 1. Setting up the Environment
I started by creating an isolated workspace on my Mac. I didn't want to mess up my global Python settings, so I created a virtual environment (`venv`). 
I installed exactly three libraries:
- `anthropic` (to talk to Claude)
- `python-dotenv` (to hide my API key securely)
- `openpyxl` (to export my results to a color-coded Excel file)

### 2. Creating the Input Data
I created a file called `user_stories.txt`. I didn't want to use fake data, so I used 7 real user stories based on a chatbot project I had previously worked on ("Dizzy Bot"). 
To really test the system, I included one terrible, vague user story: *"Make the login better."* I wanted to see how the tool handles bad requirements.

### 3. Writing the Generator (`generate_cases.py`)
I wrote a Python script that reads the text file line by line. For every user story, it sends a strict prompt to Claude. 
The most important part of my prompt was: *"Reply ONLY with a JSON array."* If Claude replied with normal text, my Python script wouldn't be able to parse it. 

### 4. Writing the Validator (`validate_output.py`)
I built a second script that acts like an automated QA Lead. It reads the generated test cases and gives them a point for:
1. Having detailed steps
2. Having an expected result
3. Being a Negative or Edge case
4. Having a descriptive title
5. Having a priority assigned

### 5. Generating Professional Output
I programmed the script to export the final test cases into three formats:
- Raw JSON (for machines/validators to read)
- Markdown (for GitHub documentation)
- Excel (for human managers to review, complete with color-coded priority columns)

---

## The Errors I Encountered & How I Solved Them

No real project goes perfectly on the first try. Here is what broke and how I fixed it:

### Error 1: The Markdown JSON Parsing Bug
**What happened:** When Claude returned the test cases, my script crashed with a JSON Decode Error.
**Why it happened:** Claude was returning perfect JSON, but it was wrapping the JSON in Markdown code blocks (e.g., ` ```json ... ``` `). The Python JSON reader choked on the backticks.
**How I solved it:** I wrote a cleaning function that checks if the string starts with backticks. If it does, it splits the string and strips out the Markdown tags before feeding it to the JSON parser.

### Error 2: The Syntax Error Cut-off
**What happened:** When running my generator script, Python threw a `SyntaxError: EOL while scanning string literal`. The script instantly died.
**Why it happened:** While copying code into my editor, the file got cut off at the very end of a print statement (`print(f"📖`). The closing quote and bracket were missing.
**How I solved it:** I learned how strict Python syntax is. I inspected the end of the file, saw the hanging string, replaced it with the complete `main()` function block, and ensured the file correctly ended with the standard `if __name__ == "__main__": main()` execution block.

### Error 3: The "Directory instead of File" Mistake
**What happened:** While trying to create my `TEST_PLAN.md` documentation file, VS Code threw a "read: is a directory" error.
**Why it happened:** I accidentally clicked the "New Folder" icon instead of the "New File" icon in the UI, creating a folder named `TEST_PLAN.md`.
**How I solved it:** I used the terminal to remove the accidental directory (`rm -rf`) and correctly created a text file in its place. 

---

## The Final Results
When I ran the completed pipeline, the tool successfully generated **58 detailed test cases** in about 60 seconds. 

My validator scored the output at an average of **4.7 out of 5.0**. 

Even for the adversarial, vague user story (*"Make the login better"*), the tool successfully deduced the context and generated 10 valid test cases (including edge cases for timeouts), scoring a 4.6/5.0. 

I successfully proved that AI can heavily accelerate QA test writing, as long as you put a strict, programmatic quality gate on top of it.
