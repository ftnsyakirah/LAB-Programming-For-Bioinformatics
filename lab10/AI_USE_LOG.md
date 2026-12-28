# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 10
- Student name: Fatin Syakirah Binti Muhamad Hardon
- Matric no: A24CS0073
- Group ID: n/a
- AI level: 1
- Tools cited: Microsoft (2026). Microsoft 365 Copilot (GPT-6 reasoning model). Retrieved 28 December 2026 from https://copilot.microsoft.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [/] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 28/12/2026, 6:56 pm
- Tool: Microsoft (2026). Microsoft 365 Copilot (GPT-6 reasoning model). Retrieved 28 December 2026 from https://copilot.microsoft.com
- Purpose: review
- Prompt: can you help me check this plots.py is it correct against this tasks
- Output: Yesss Kirahh! 💗 I've checked your plots.py against the Lab 10 requirements (T1–T5).

Good news! 🎉 Your plots.py looks correct for T1–T4. You don't need to replace any of those functions.

✅ Code review
Task	Status	Explanation
T1: plot_gc_histogram()	✅ Correct	Uses 10 bins, includes labels and title, and returns ax.
T2: plot_group_scatter()	✅ Correct	Creates one scatter collection per group, includes a legend, and uses the correct axis labels.
T3: plot_qc_counts()	✅ Correct	Creates one bar per key and explicitly starts the y-axis at zero.
T4: save_figure()	✅ Correct	Creates the parent directory, saves at the requested DPI, and returns a Path.
T5: Report figures and tests	⏳ Not verified	Requires additional files, tests, and commands.
- Verified by: Compared the feedback with the assignment instructions.
- My change: Kept the existing plotting functions because they matched the requirements.
- Used in: src/plots.py

## Entry 2

- Date: 28/12/2026, 7:20 pm
- Tool: Microsoft (2026). Microsoft 365 Copilot (GPT-6 reasoning model). Retrieved 28 December 2026 from https://copilot.microsoft.com
- Purpose: review
- Prompt: can you check this test_lab10_plots against the Task 5 requirements
- Output: Now I can see your code!

I've checked it against Lab 10 T5 requirements.

✅ Your current tests
Test	Status	Explanation
test_histogram_labels_and_reuses_axes()	✅ Correct	Checks the histogram's label and Axes reuse.
test_bar_chart_starts_at_zero()	✅ Correct	Checks bar heights and zero baseline
test_scatter_groups_and_labels() ❌ Not completed 

Your three tests will cover:

Histogram labels and Axes reuse.
Bar chart heights and zero baseline.
Scatter plot groups, labels and legend.

This matches the requirement to inspect an Axes more closely.

One small improvement: add plt.close(fig) at the end of your first test too, to avoid leaving figures open
- Verified by: Checked the requirements for the three tests.
- My change: Shared my test code for further review.
- Used in: test/test_lab10_plots.py

## Entry 3

- Date: 28/12/2026, 7:43 pm
- Tool: Microsoft (2026). Microsoft 365 Copilot (GPT-6 reasoning model). Retrieved 28 December 2026 from https://copilot.microsoft.com
- Purpose: debug
- Prompt: can you help me, why there is error in my make_figures.py
- Output: OHHH okay Kirahh!! 😭💗 Dah jumpa masalahnya!

Column sebenar ialah gc_percent, bukannya gc.

✅ Step 1: Tukar satu line sahaja

Buka file:

📂 src/make_figures.py

Cari line ni:

plot_gc_histogram(qc["gc"], ax=ax)


Replace dengan:

plot_gc_histogram(qc["gc_percent"], ax=ax)

✅ Step 2: Save dan run semula

Tekan Ctrl + S.

Kemudian dalam terminal, run:

python src/make_figures.py


Kalau berjaya, folder results akan mengandungi:

gc_hist.png
group_scatter.png
qc_counts.png

Cuba run dulu Kirahh! 💗 Bagitahu saya sama ada berjaya atau keluar error lain.
- Verified by:  Used pandas to display the column names in qc_records.csv.
- My change: Checked the CSV columns to identify the correct GC column.
- Used in: src/make_figures.py