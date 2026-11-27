# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 7
- Student name: Fatin Syakirah Binti Muhamad Hardon
- Matric no: A24CS0073
- Group ID: n/a
- AI level: 1
- Tools cited: Microsoft (2026), Copilot. Retrieved 27 November 2026 from https://copilot.microsoft

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 27 November 2026, 6:36 PM
- Tool: Microsoft (2026), Copilot. Retrieved 27 November 2026 from https://copilot.microsoft
- Purpose: debug
- Prompt: why there is 2 failed??
- Output: Aha Kirah, I found the problem immediately 😆
The recursion error comes from this:
@property
def name(self) -> str:
    return self.name

This creates an infinite loop:
self.name
↓
calls name property
↓
return self.name
↓
calls name property again
↓
return self.name
↓
forever...

Python eventually gives:
RecursionError: maximum recursion depth exceeded

Fix
Change it:
@property
def name(self) -> str:
    return self._name

because in __init__ you stored:
self._name = name
self._sequence = sequence

So both properties should return the private variables:
@property
def name(self) -> str:
    return self._name

@property
def sequence(self) -> str:
    return self._sequence

Why did both tests fail?
The second test: test_reverse_complement_visible
also uses: self.name
inside:
def reverse_complement(self):
    rc = reverse_complement(self.sequence)
    return DNASequence(f"{self.name}_rc", rc)

When Python tries: self.name
it enters the broken property and gets stuck.
So:
✅ test_dnasequence_visible fails
✅ test_reverse_complement_visible fails
and I expect those 2 failed tests should become passed.

If there's still any failure after that, paste the new pytest output and I'll help you fix the remaining one. 🚀
- Verified by: I ran pytest and check if there is error.
- My change: I update the code like the AI recommend for me.
- Used in: models.py
