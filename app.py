import streamlit as st
from pypdf import PdfReader

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="centered"
)

st.title("📄 AI Resume Analyzer")
st.write(
    "Upload your resume and compare it with a job description "
    "to identify matching and missing keywords."
)

st.divider()

# Resume Upload
st.subheader("📄 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"]
)

resume_text = ""

if uploaded_file is not None:

    try:
        reader = PdfReader(uploaded_file)

        for page in reader.pages:
            text = page.extract_text()

            if text:
                resume_text += text

        st.success("Resume uploaded successfully! ✅")

    except Exception:
        st.error("Unable to read this PDF. Please try another file.")

# Job Description
st.subheader("💼 Job Description")

job = st.text_area(
    "Paste the job description here",
    height=250,
    placeholder="Example: We are looking for a Python developer with SQL, Git and Machine Learning skills..."
)

# Analyze Button
if st.button("🔍 Analyze Resume", use_container_width=True):

    if not resume_text:
        st.warning("Please upload your resume PDF first.")

    elif not job.strip():
        st.warning("Please enter the job description.")

    else:

        # Convert text into words
        resume_words = set(
            resume_text.lower().split()
        )

        job_words = set(
            job.lower().split()
        )

        # Find matching and missing keywords
        matching_words = resume_words.intersection(job_words)

        missing_words = job_words - resume_words

        # Calculate match score
        if len(job_words) > 0:

            score = int(
                (len(matching_words) / len(job_words)) * 100
            )

        else:

            score = 0

        # Match message
        if score >= 70:

            message = "Excellent Match! 🚀"

        elif score >= 40:

            message = "Good Match! 👍"

        else:

            message = "Needs Improvement 📈"

        st.success("Resume Analysis Completed! 🎉")

        # Score
        st.subheader("📊 Resume Match Score")

        st.progress(
            min(score, 100)
        )

        st.metric(
            "Match Score",
            f"{score}%"
        )

        st.subheader(message)

        st.divider()

        # Matching Keywords
        st.subheader("✅ Matching Keywords")

        if matching_words:

            st.write(
                ", ".join(
                    list(matching_words)[:30]
                )
            )

        else:

            st.write(
                "No matching keywords found."
            )

        # Missing Keywords
        st.subheader("⚠️ Possible Missing Keywords")

        if missing_words:

            st.write(
                ", ".join(
                    list(missing_words)[:30]
                )
            )

        else:

            st.write(
                "No major missing keywords found."
            )

        # Suggestions
        st.subheader("💡 Improvement Suggestions")

        st.write(
            "• Add relevant skills from the job description "
            "if you genuinely have them."
        )

        st.write(
            "• Highlight your technical skills and projects clearly."
        )

        st.write(
            "• Use relevant keywords that accurately describe "
            "your experience."
        )

        st.write(
            "• Keep your resume clear, concise and easy to read."
        )

st.divider()

st.caption(
    "Built with Python, Streamlit and PyPDF"
)