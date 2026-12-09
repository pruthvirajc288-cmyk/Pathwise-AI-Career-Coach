"""Pathwise: an educational, rule-based career planning dashboard."""

from io import BytesIO
import re

import pandas as pd
import streamlit as st

try:
    from pypdf import PdfReader
except ImportError:  # Keep the app's other pages usable if PDF support is missing.
    PdfReader = None


# Each skill is stored as (display name, importance weight, base benchmark).
TRACKS = {
    "Full-Stack": [("HTML/CSS", 1.0, 3), ("JavaScript", 1.2, 4), ("React", 1.2, 4), ("Backend/API development", 1.2, 4), ("Databases/SQL", 1.0, 3), ("Git/GitHub", .8, 3), ("Testing", .8, 3), ("Security basics", .9, 3), ("Deployment", .9, 3), ("Problem solving", 1.0, 4)],
    "AI/ML": [("Python", 1.2, 4), ("Mathematics/statistics", 1.1, 3), ("Data cleaning", 1.0, 3), ("Pandas/NumPy", 1.1, 4), ("Machine learning", 1.2, 4), ("Model evaluation", 1.0, 3), ("Deep learning basics", .9, 3), ("SQL", .8, 3), ("Git/GitHub", .8, 3), ("Model deployment", .9, 3)],
    "Cloud": [("Linux", 1.0, 3), ("Networking", 1.1, 4), ("Python/scripting", .9, 3), ("Cloud fundamentals", 1.2, 4), ("Identity and access", 1.0, 3), ("Storage and databases", 1.0, 3), ("Containers", 1.0, 3), ("Monitoring", .8, 3), ("Security basics", 1.0, 3), ("Infrastructure as code", 1.0, 3)],
    "DevOps": [("Linux", 1.0, 3), ("Git/GitHub", .9, 3), ("Python/scripting", .9, 3), ("CI/CD", 1.2, 4), ("Docker", 1.1, 4), ("Kubernetes basics", 1.0, 3), ("Cloud fundamentals", 1.1, 4), ("Monitoring/logging", .9, 3), ("Networking", .9, 3), ("Infrastructure as code", 1.0, 3)],
}
LEVELS = {"Junior": 1.0, "Mid-level": 1.15, "Senior": 1.3, "Staff": 1.45}
ROADMAP = {
    "Full-Stack": [("Learn", "Revise HTML, CSS, JavaScript and React. Build a responsive profile page.", "MDN Web Docs"), ("Build", "Create a small CRUD application with an API and database.", "React documentation"), ("Validate", "Add input validation, tests and Git version control; ask a peer to review.", "Git documentation"), ("Ship", "Deploy your application, write a README and record a short demo.", "Vercel documentation")],
    "AI/ML": [("Learn", "Practise Python, basic statistics and data handling.", "Python and pandas documentation"), ("Build", "Clean a small public dataset and train a simple baseline model.", "scikit-learn documentation"), ("Validate", "Evaluate the model with suitable metrics and explain limitations.", "Google Machine Learning Crash Course"), ("Share", "Package your work in a notebook or small app with a clear README.", "GitHub documentation")],
    "Cloud": [("Learn", "Study networking, Linux commands and cloud fundamentals.", "AWS Skill Builder"), ("Build", "Deploy a small static site in a cloud learning environment.", "AWS documentation"), ("Validate", "Review identity permissions, logs, monitoring and cost controls.", "AWS Well-Architected"), ("Document", "Draw the architecture and write deployment and security notes.", "Cloud provider architecture docs")],
    "DevOps": [("Learn", "Practise Linux, Git and simple Python or shell scripts.", "Linux and Git documentation"), ("Build", "Containerise a small sample application.", "Docker getting started"), ("Validate", "Create a basic CI workflow and add automated checks.", "GitHub Actions documentation"), ("Observe", "Add logs and health checks; document a deployment workflow.", "Kubernetes documentation")],
}
SALARY_USD = {"Full-Stack": (70000, 115000), "AI/ML": (85000, 140000), "Cloud": (80000, 130000), "DevOps": (80000, 130000)}
KEYWORDS = ["python", "sql", "git", "communication", "problem solving", "teamwork", "machine learning", "cloud", "testing", "javascript", "react", "linux"]
SECTIONS = ["education", "experience", "projects", "skills"]


def benchmark_for(base_target: int, level_factor: float) -> int:
    """Scale a sample benchmark for the selected level, capped at five."""
    return min(5, round(base_target * level_factor))


def calculate_skill_gaps(track: str, level: str, ratings: dict[str, int]) -> tuple[pd.DataFrame, int]:
    """Return per-skill gaps and a weighted readiness score from 0 to 100."""
    rows = []
    earned, possible = 0.0, 0.0
    for skill, weight, base in TRACKS[track]:
        target = benchmark_for(base, LEVELS[level])
        current = max(1, min(5, int(ratings.get(skill, 1))))
        gap = max(0, target - current)
        rows.append({"Competency": skill, "Your rating": current, "Benchmark": target,
                     "Weight": weight, "Gap": gap, "Gap %": round(gap / target * 100),
                     "Weighted gap": round(gap * weight, 2)})
        earned += min(current, target) * weight
        possible += target * weight
    return pd.DataFrame(rows).sort_values("Weighted gap", ascending=False), round(earned / possible * 100) if possible else 0


def mask_personal_data(text: str) -> str:
    """Mask common contact details before showing extracted resume text."""
    text = re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", "[EMAIL]", text)
    text = re.sub(r"(?<!\d)(?:\+?\d[\d\s().-]{8,}\d)(?!\d)", "[PHONE]", text)
    return re.sub(r"https?://\S+|www\.\S+", "[URL]", text)


def extract_resume(uploaded_file) -> str:
    """Read text uploads directly and extract text from PDF pages in memory."""
    data = uploaded_file.getvalue()
    if uploaded_file.name.lower().endswith(".txt"):
        return data.decode("utf-8-sig", errors="replace")
    if uploaded_file.name.lower().endswith(".pdf"):
        if PdfReader is None:
            raise RuntimeError("PDF support is not installed. Install the packages in requirements.txt.")
        reader = PdfReader(BytesIO(data))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    raise ValueError("Please upload a PDF or TXT file.")


def review_resume(raw_text: str) -> dict:
    """Provide a transparent checklist score; this is not a real ATS engine."""
    safe_text = mask_personal_data(raw_text)
    lower = safe_text.lower()
    sections = [section for section in SECTIONS if re.search(rf"\b{section}\b", lower)]
    keywords = [word for word in KEYWORDS if word in lower]
    bullets = [line.strip() for line in safe_text.splitlines() if line.strip().startswith(("-", "â€¢", "*"))]
    score = round((len(sections) / len(SECTIONS) * 40) + (len(keywords) / len(KEYWORDS) * 35) + (min(len(bullets), 5) / 5 * 25))
    feedback = []
    missing = [section.title() for section in SECTIONS if section not in sections]
    if missing:
        feedback.append("Add clear section headings where relevant: " + ", ".join(missing) + ".")
    if not bullets:
        feedback.append("Use short bullet points to describe your work and projects.")
    elif not any(re.search(r"\b(increased|reduced|built|created|improved|developed|automated|led)\b", line, re.I) for line in bullets):
        feedback.append("Start bullets with action verbs such as Built, Developed, Improved or Automated.")
    if bullets and not any(re.search(r"\b\d+%?|\b\d+\s*(users|projects|hours|teams)", line, re.I) for line in bullets):
        feedback.append("Where truthful, add measurable results such as time saved or number of users.")
    if not feedback:
        feedback.append("Good starting structure. Tailor skills and project bullets to each role and verify every claim.")
    return {"safe_text": safe_text, "sections": sections, "keywords": keywords, "bullets": bullets, "score": score, "feedback": feedback}



def main():
    """Render the Streamlit pages when this file is run as an app."""
    st.set_page_config(page_title="Pathwise | Career Coach", page_icon="ðŸ§­", layout="wide")

    with st.sidebar:
        st.title("ðŸ§­ Pathwise")
        st.caption("Career planning for engineers")
        page = st.radio("Navigate", ["Overview", "Skill assessment", "Skill-gap analysis", "4-week roadmap", "Resume review", "Salary & progression"])
        st.divider()
        track = st.selectbox("Career track", list(TRACKS))
        level = st.selectbox("Target level", list(LEVELS))
        st.caption("Benchmarks are sample learning targets, not official standards.")

    st.title("ðŸ§­ Pathwise")
    st.caption("Explore a career track, assess your skills and turn gaps into practical next steps.")
    st.info("Educational project: scoring and resume checks use transparent local rules. No AI model or live ATS is connected. Salary examples are illustrative US estimates, not live market data.")

    if page == "Overview":
        st.subheader("Your career planning dashboard")
        st.write(f"Selected path: **{track} Â· {level}**. Start by rating your skills, then use the gap analysis to choose what to practise.")
        ratings = st.session_state.get(f"ratings_{track}", {skill: 2 for skill, _, _ in TRACKS[track]})
        gap_df, readiness = calculate_skill_gaps(track, level, ratings)
        a, b, c = st.columns(3)
        a.metric("Career readiness", f"{readiness}%")
        b.metric("Skills in this track", len(TRACKS[track]))
        c.metric("Skills below benchmark", int((gap_df["Gap"] > 0).sum()))
        st.subheader("Suggested next steps")
        st.markdown("1. **Assess:** record your current confidence for each competency.\n2. **Prioritise:** review your highest weighted skill gaps.\n3. **Practise:** follow a four-week plan and update your ratings.")
        st.caption("This score is a planning aid based on your self-ratings and sample benchmarks; it does not predict hiring outcomes.")

    elif page == "Skill assessment":
        st.subheader("Skill taxonomy matrix")
        st.write(f"Rate your current confidence for the **{track}** track from 1 (beginner) to 5 (strong).")
        ratings = {}
        columns = st.columns(2)
        for index, (skill, _, _) in enumerate(TRACKS[track]):
            with columns[index % 2]:
                ratings[skill] = st.slider(skill, 1, 5, int(st.session_state.get(f"ratings_{track}", {}).get(skill, 2)), key=f"{track}_{skill}")
        st.session_state[f"ratings_{track}"] = ratings
        st.success("Your ratings are saved in this browser session for this track.")

    elif page == "Skill-gap analysis":
        st.subheader("Skill-gap engine")
        ratings = st.session_state.get(f"ratings_{track}", {skill: 2 for skill, _, _ in TRACKS[track]})
        df, readiness = calculate_skill_gaps(track, level, ratings)
        first, second, third = st.columns(3)
        first.metric("Readiness score", f"{readiness}%")
        second.metric("Skills assessed", len(df))
        third.metric("Priority gaps", int((df["Gap"] > 0).sum()))
        st.caption("Readiness = weighted sum of your ratings capped at each benchmark Ã· weighted sum of benchmarks. Every skill weight and benchmark is shown below.")
        st.dataframe(df[["Competency", "Your rating", "Benchmark", "Weight", "Gap", "Gap %", "Weighted gap"]], width="stretch", hide_index=True)
        st.bar_chart(df.set_index("Competency")[["Your rating", "Benchmark"]])
        st.markdown("**Top three priorities**")
        for _, row in df.head(3).iterrows():
            st.write(f"- **{row['Competency']}** â€” gap {int(row['Gap'])} level(s), weighted priority {row['Weighted gap']}.")

    elif page == "4-week roadmap":
        st.subheader("Your four-week learning roadmap")
        st.write("Use each week to learn, build, validate and share one small piece of work.")
        default_ratings = {skill: 2 for skill, _, _ in TRACKS[track]}
        gap_df, _ = calculate_skill_gaps(track, level, st.session_state.get(f"ratings_{track}", default_ratings))
        priorities = [row["Competency"] for _, row in gap_df.head(3).iterrows() if row["Gap"] > 0]
        if priorities:
            st.info("Consider focusing your practical tasks on: " + ", ".join(priorities))
        for week, (phase, task, resource) in enumerate(ROADMAP[track], start=1):
            with st.expander(f"Week {week} Â· {phase}", expanded=week == 1):
                st.write(task)
                if priorities:
                    st.write(f"**Personal focus:** connect this week's work to **{priorities[(week - 1) % len(priorities)]}** where possible.")
                st.caption(f"Suggested resource: {resource}")
        st.caption("Resource names are suggestions. Prefer current official documentation and free learning materials.")

    elif page == "Resume review":
        st.subheader("Resume checklist review")
        st.write("Upload a PDF or TXT file. Text is extracted in memory and is not saved by this app. The score is a local checklist, not an ATS result.")
        uploaded = st.file_uploader("Choose a resume", type=["pdf", "txt"], help="Avoid uploading information you do not want processed in this browser session.")
        pasted = st.text_area("Or paste resume text", height=180, placeholder="Paste text here instead of uploading a file.")
        if st.button("Review resume", type="primary"):
            try:
                text = extract_resume(uploaded) if uploaded is not None else pasted
                if not text.strip():
                    st.warning("Upload a readable file or paste some resume text first.")
                else:
                    result = review_resume(text)
                    left, middle, right = st.columns(3)
                    left.metric("Rule-based checklist score", f"{result['score']}/100")
                    middle.metric("Sections found", f"{len(result['sections'])}/{len(SECTIONS)}")
                    right.metric("Bullet points found", len(result["bullets"]))
                    st.write("**Detected sections:** " + (", ".join(section.title() for section in result["sections"]) or "None"))
                    st.write("**Matched sample keywords:** " + (", ".join(result["keywords"]) or "None"))
                    st.markdown("**Suggestions**")
                    for item in result["feedback"]:
                        st.write("- " + item)
                    with st.expander("View text with common contact details masked"):
                        st.text(result["safe_text"])
                    st.caption("The checks look for four headings, 12 selected words and up to five bullets. They do not judge writing quality or guarantee ATS compatibility.")
            except Exception as error:
                st.error(f"Could not read this resume: {error}")
        st.caption("Uploads stay in app memory for processing and are not written to project files. Clear the uploader or close the session to remove the displayed input.")

    elif page == "Salary & progression":
        st.subheader("Salary and career progression")
        low, high = SALARY_USD[track]
        st.metric(f"{track} illustrative US base-pay range", f"${low:,}â€“${high:,} / year")
        st.caption("Currency: USD Â· Country: United States Â· Broad illustrative estimates only, not live salary data, a forecast or a guarantee. Actual pay varies by location, experience and employer.")
        progress = pd.DataFrame({"Career stage": ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5"], "Example milestone": ["Build foundations", "Complete portfolio projects", "Work more independently", "Own larger tasks", "Mentor or specialise"]})
        st.dataframe(progress, width="stretch", hide_index=True)
        st.caption("The milestones are a discussion aid, not a fixed career timeline.")

    st.divider()
    st.caption("Pathwise Â· Educational Python project Â· Sample benchmarks and rules can be edited in app.py.")


if __name__ == "__main__":
    main()

