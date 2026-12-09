# Pathwise — Practical and Viva Preparation

## 1. Project introduction

Pathwise is a Python web application built with Streamlit. It helps engineering students explore career tracks, assess skills, understand learning gaps, plan four weeks of practice and check basic resume structure. The four tracks are Full-Stack, AI/ML, Cloud and DevOps.

## 2. Problem statement

Students may be unsure which skills a career path involves or what to learn next. Pathwise organises sample skills and learning suggestions in one place. Its benchmarks are educational examples, not official standards.

## 3. Objectives

- Let a student rate ten skills for a selected track.
- Compare self-ratings with sample target benchmarks.
- Calculate a clear weighted readiness score and rank gaps.
- Suggest a four-week practice roadmap.
- Give basic, local resume checklist feedback for PDF or TXT input.
- Show illustrative salary ranges and career milestones with limitations.

## 4. Python concepts used

The project demonstrates variables, strings, numbers, lists, dictionaries, tuples, loops, conditional statements, functions, imports, exception handling and simple data processing. The application uses Streamlit controls to collect inputs and display outputs. Pandas stores and sorts skill-gap rows in a DataFrame.

## 5. Variables and data types

- `TRACKS` is a dictionary. Each key is a career name; its value is a list of tuples containing a skill name, weight and benchmark.
- `LEVELS` is a dictionary mapping a level name to a number used to scale benchmarks.
- `ratings` is a dictionary of skill names and integer ratings.
- `rows` is a list of dictionaries; each dictionary describes one skill result.
- `readiness` and `score` are integers from 0 to 100.
- `safe_text` and `feedback` contain strings shown in the resume review.

## 6. Operators and control statements

Arithmetic operators calculate weighted scores and percentages. Comparisons and `if` statements handle empty resume text, missing sections and gaps. `for` loops build the rating controls and process skills. `max` and `min` keep ratings and benchmarks inside their allowed ranges.

## 7. Functions and classes

The program uses functions rather than custom classes because each calculation is a small reusable task:

- `benchmark_for` scales and caps a target benchmark.
- `calculate_skill_gaps` builds the results table and readiness score.
- `mask_personal_data` replaces common contact details before displaying resume text.
- `extract_resume` reads PDF or TXT bytes in memory.
- `review_resume` checks headings, keywords and bullet points, then returns feedback.

The application in `app.py` does not define a custom class. The test file defines a small `UploadedFile` helper class so TXT and PDF extraction can be tested without a browser upload. An object is an instance of a class; each test creates an `UploadedFile` object with a filename and byte content.

## 8. Modules and libraries

- `streamlit` creates the web interface, navigation, controls, messages and charts.
- `pandas` creates and sorts the skill results table.
- `re` uses regular expressions to find headings and mask contact details.
- `io.BytesIO` allows the PDF reader to process uploaded bytes in memory.
- `pypdf` extracts text from PDF pages.
- `unittest` checks reusable functions using Python's standard library.
- `streamlit.testing.v1.AppTest` was used during manual UI verification to render each page and exercise the form.

## 9. Input and output

Inputs include a selected track and level, slider ratings, and optional pasted or uploaded resume content. Outputs include score cards, a skill table, chart, priority list, roadmap, resume suggestions and salary/progression examples. Streamlit session state keeps skill ratings during the current browser session.

## 10. Working procedure

1. The user selects a career track and target level in the sidebar.
2. The user enters ratings in Skill assessment.
3. The app looks up each skill's weight and base benchmark.
4. `benchmark_for` adjusts a benchmark for the selected level, capped at 5.
5. `calculate_skill_gaps` calculates gaps and the weighted readiness score.
6. The gap page sorts skills to show the highest priorities.
7. The roadmap uses those priorities to personalise weekly focus.
8. The resume page extracts or accepts text, masks common contact details in its preview, then applies a checklist score.
9. Salary & progression displays clearly labelled illustrative US figures and example milestones.

## 11. Advantages and applications

Pathwise puts career exploration, self-assessment and planning in one simple dashboard. Students can use it to start a portfolio plan, prepare topics for further study or practise explaining how data and rules produce an output. It is an educational guide and should be combined with current research, mentors and official learning resources.

## 12. Important source-code sections

At the top of `app.py`, the dictionaries define the tracks, sample weights, benchmarks, roadmaps, keywords and salary examples. The reusable functions below them perform calculations and resume checks. The sidebar chooses the page, career and level. The page-selection `if`/`elif` blocks render each module. The Streamlit session state stores ratings during the session. `requirements.txt` lists the packages, while `.streamlit/config.toml` defines the visual theme.

The readiness formula is:

`100 × (sum of min(rating, benchmark) × weight) / (sum of benchmark × weight)`

For the resume checklist, the score combines heading coverage (40 points), selected keyword coverage (35 points) and up to five bullets (25 points). It is a local rule, not a real ATS score.

## 13. Viva questions and simple answers

1. **What is Pathwise?** — A Streamlit career planning dashboard for engineering students.
2. **What problem does it address?** — It helps organise skills to learn and suggests next steps.
3. **Which language is used?** — Python.
4. **What is Streamlit?** — A Python library for building interactive web apps.
5. **What is Pandas used for?** — It stores, sorts and displays skill analysis rows in a DataFrame.
6. **What are the four career tracks?** — Full-Stack, AI/ML, Cloud and DevOps.
7. **How many skills are assessed per track?** — Ten sample skills.
8. **What is a dictionary?** — A collection of key and value pairs.
9. **Where is a dictionary used?** — `TRACKS` maps track names to skill data.
10. **What is a tuple?** — An ordered, unchangeable group of values.
11. **Why are skill definitions tuples?** — Each one groups a name, weight and benchmark.
12. **What is a list?** — An ordered collection that can hold multiple items.
13. **Where are lists used?** — Track skills, weekly plans and feedback are lists.
14. **What is a variable?** — A named place to hold a value.
15. **Give a variable example.** — `readiness` stores the calculated score.
16. **What is a function?** — A reusable block of code that performs a task.
17. **Name one project function.** — `calculate_skill_gaps` calculates gaps and readiness.
18. **What does `return` do?** — It sends a result back from a function.
19. **What does a loop do?** — It repeats code for each item in a collection.
20. **Where is a loop used?** — The app loops over skills to make sliders and calculate rows.
21. **What is a conditional statement?** — Code that chooses an action based on a condition.
22. **How is `if` used in resume review?** — It decides which suggestions to show based on detected content.
23. **What is an operator?** — A symbol or word that performs a calculation or comparison.
24. **How is a skill gap calculated?** — It is the benchmark minus the rating, with negative gaps set to zero.
25. **What does a skill weight mean?** — It sets the relative importance used in the sample calculation.
26. **How is readiness calculated?** — Weighted achieved points divided by weighted target points, as a percentage.
27. **Why cap ratings at the target in readiness?** — Extra ratings cannot increase the score beyond the benchmark.
28. **What does `min` do?** — It returns the smaller value, used here to cap a score.
29. **What does `max` do?** — It returns the larger value, used here to prevent negative gaps.
30. **What is a DataFrame?** — A table-like data structure provided by Pandas.
31. **How are priority skills selected?** — The table is sorted by weighted gap from largest to smallest.
32. **What is a regular expression?** — A pattern used to find or replace text.
33. **How does the resume tool read TXT files?** — It decodes the uploaded bytes as UTF-8 text.
34. **How does it read PDFs?** — `pypdf` extracts text from each PDF page in memory.
35. **Can it read scanned PDFs?** — Usually not; scanned images need OCR, which is not included.
36. **Is the resume score produced by AI?** — No. It is a transparent local checklist rule.
37. **Does the app claim to be a real ATS?** — No. It checks a few structure and keyword signals only.
38. **How does the app protect resume details in the preview?** — It masks common email, phone-like and URL text.
39. **Are uploaded resumes saved?** — The app does not write them to project files; they are processed in memory.
40. **What is exception handling?** — Handling errors so the program can show a useful message instead of crashing.
41. **Where is exception handling used?** — Resume reading catches errors and displays an explanation.
42. **What is session state?** — Streamlit storage that preserves values during the current user session.
43. **Why use session state for ratings?** — It keeps ratings when navigating between pages.
44. **Are salary values live?** — No. They are broad illustrative US dollar examples.
45. **Are benchmarks official industry standards?** — No. They are sample educational targets.
46. **What does `requirements.txt` do?** — It lists packages needed to install and run the app.
47. **What does `.gitignore` do?** — It tells Git to skip local environments and private files.
48. **How can the app be run locally?** — Run `python -m streamlit run app.py` in the project environment.
49. **What is a unit test?** — A small check of one piece of program behavior.
50. **How can the calculation tests be run?** — Run `python -m unittest test_app.py`.
51. **Does the application define a custom class?** — No. The test file defines `UploadedFile` only as a helper object for checking file extraction.

