# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 11
- Student name: Fatin Syakirah Binti Muhamad Hardon
- Matric no: A24CS0073
- Group ID: n/a
- AI level: 1
- Tools cited: Microsoft 365 Copilot (GPT-6 reasoning model), accessed 2 January 2027 from https://copilot.microsoft.com
## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 2 January 2027, 3:19 pm
- Tool: Microsoft 365 Copilot (GPT-6 reasoning model), accessed 2 January 2027 from https://copilot.microsoft.com
- Purpose: review
- Prompt: can you help me review bio_tools.py code.. this is my tasks on lab 11
- Output: Task	Status	What needs to be done
T1: read_records	✅ Correct	No changes needed
T2: translate_record	❌ Small error	Fix sequence trimming
T2: gc_table	✅ Correct	No changes needed
T3: pairwise_score	✅ Correct	No changes needed
T4: find_orfs	❌ Incomplete	Implement the function
T5: filter_fastq	✅ Correct	No changes needed
T6: Agreement tests	⏳ Pending	Add three tests and run checks
- Verified by: Compared the feedback with the assignment instructions.
- My change: I used the suggestions to improve my translation function and the ORF function. 
- Used in: src/bio_tools.py


## Entry 2

- Date: 2 January 2027, 4:27 pm
- Tool: Microsoft 365 Copilot (GPT-6 reasoning model), accessed 2 January 2027 from https://copilot.microsoft.com
- Purpose: review
- Prompt: can you help me review test_lab11_agreement.py code, if it follow the instruction of task 6
- Output: Your code is almost correct, but I recommend one improvement.

✅ 1. Review of your current tests
Test	Status	Explanation
test_translate_agreement	✅ Correct	Compares your translation function with Biopython.
test_gc_agreement	✅ Correct	Compares your GC percentage with Biopython.
test_translate_partial_codon	⚠️ Improve	Tests incomplete codons but uses the same translation function as the first test.

The main issue: Task 6 asks for three agreement tests comparing your own functions against Biopython.

Your third test is valid, but it would be better to test another function rather than repeat translation.
- Verified by: I ran python -m pytest and got 8 passed. I also ran python -m ruff check src, and all checks passed.
- My change: I replaced the third test with test_alignment_agreement to compare my alignment function with Biopython. This helped me test three different functions instead of repeating translation.
- Used in: tests\test_lab11_agreement.py
