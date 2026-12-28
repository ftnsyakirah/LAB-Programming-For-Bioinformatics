# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 9
- Student name: Fatin Syakirah Binti Muhamad Hardon
- Matric no: A24CS0073
- Group ID: n/a
- AI level: 1
- Tools cited: Microsoft (2026). Microsoft 365 Copilot (GPT-6 reasoning model). Retrieved 28 December 2026 from https://copilot.microsoft.com.

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 28/12/2026, 2:17 pm
- Tool: Microsoft (2026). Microsoft 365 Copilot (GPT-6 reasoning model). Retrieved 28 December 2026 from https://copilot.microsoft.com.
- Purpose: review 
- Prompt:  This is my tables.py file and T1-T5 file, can you help me review my code against this tasks
- Output: Okay Kirah! 💗 I've checked your tables.py against the T1–T5 requirements.

Good news! You've already completed most of T3 and T4 correctly! 🎉

Let's check what still needs to be done.

✅ Current progress
Task	Status	What needs to be done
T1: load_expression, validate_table	❌ Not completed	Implement both functions
T2: clean_expression	❌ Not completed	Implement cleaning steps
T3: merge_metadata	✅ Looks correct	Already implemented
T4: group_summary, to_long	✅ Looks correct	Already implemented
T5: Tests and Ruff 	❌ Not completed	Add three tests for clean_expression

Your existing T3 and T4 functions follow the assignment requirements, so you don't need to replace them.

Let's do one function at a time so it's easier to understand. 💗
- Verified by: Compared the suggestions with the Lab 9 requirements.
- My change: Used the feedback to identify which functions needed to be completed.
- Used in: src/tables.py

## Entry 2

- Date: 28/12/2026, 4:17 pm
- Tool: Microsoft (2026). Microsoft 365 Copilot (GPT-6 reasoning model). Retrieved 28 December 2026 from https://copilot.microsoft.com.
- Purpose: How to check my output
- Output: Okeee Kirah! 💗 Nak tengok output clean_expression() kan? Jom kita buat dekat VS Code Terminal.

Step 1: Buka Terminal
Buka VS Code.
Klik Terminal → New Terminal.
Pastikan terminal berada dalam folder utama project (yang ada folder src dan data).
Step 2: Run code ni

Copy dan paste command ni dalam terminal:

python -c "from src.tables import load_expression, clean_expression; df = load_expression('data/expression_raw.csv'); cleaned, log = clean_expression(df); print(log); print(cleaned.head())"


Tekan Enter.

Step 3: Check output

Bahagian log sepatutnya menunjukkan:

{
    'rows_in': 25,
    'rows_out': 23,
    'duplicates_removed': 1,
    'invalid_removed': 1,
    'missing_filled': 2
}


Kemudian, terminal akan paparkan 5 rows pertama daripada cleaned DataFrame.

Step 4: Check result

✅ Kalau log sama seperti expected output, bagus!

❌ Kalau ada error atau nombor tak sama, copy output terminal dan hantar dekat saya.

Kita check sama-sama sebelum sambung T5. 💗
- Verified by: Compared the expected cleaning log with the assignment requirements.
- My change:  Used the instructions to understand how to check the cleaning output.
- Used in: test/test_lab09_tables.py
