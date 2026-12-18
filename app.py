
# ============================================================
# AI INTERVIEWER
# Premium Warm White & Sandal Theme
# MongoDB Authentication
# ============================================================

import streamlit as st
import streamlit.components.v1 as components

# Authentication
from auth import sign_out, is_authenticated
from auth_ui import show_auth_page

# Application modules
from utils import read_resume, clean_one_line
from ai_helpers import make_questions, score_interview

from avatar import (
    get_minutes_left,
    create_interviewer,
    get_conversation_text,
    E9,
    E12,
    E13
)


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Interviewer",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. HTML RENDERING HELPER
# ============================================================

def render_html(content):
    """Render HTML safely using Streamlit's HTML component."""
    st.html(content)


# ============================================================
# 3. GLOBAL WEBSITE THEME
# ============================================================

def apply_global_theme():

    st.html("""
    <style>

    :root {
        --warm-white: #FAF9F6;
        --soft-sandal: #F2EADF;
        --light-beige: #E9DCCB;
        --sandal: #A88D72;
        --dark-brown: #493D33;
        --muted-brown: #766657;
        --border-color: #E7DED2;
    }

    .stApp {
        background-color: #FAF9F6;
        color: #493D33;
    }

    [data-testid="stMain"] {
        background-color: #FAF9F6;
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 1250px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    /* Sidebar */

    [data-testid="stSidebar"] {
        background-color: #F2EADF;
        border-right: 1px solid #E7DED2;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #493D33;
    }

    /* Typography */

    h1, h2, h3, h4 {
        color: #493D33 !important;
        font-weight: 650 !important;
        letter-spacing: -0.5px;
    }

    p, label, .stMarkdown {
        color: #766657;
    }

    /* Buttons */

    .stButton > button,
    .stLinkButton > a {
        background-color: #A88D72;
        color: white;
        border: 1px solid #A88D72;
        border-radius: 10px;
        min-height: 43px;
        font-weight: 600;
        transition: 0.2s ease;
    }

    .stButton > button:hover,
    .stLinkButton > a:hover {
        background-color: #493D33;
        color: white;
        border-color: #493D33;
    }

    .stButton > button:disabled {
        background-color: #E9DCCB;
        color: #766657;
        border-color: #E9DCCB;
    }

    /* Input fields */

    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {
        background-color: white;
        color: #493D33;
        border: 1px solid #E7DED2;
        border-radius: 9px;
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus {
        border-color: #A88D72;
        box-shadow: 0 0 0 1px #A88D72;
    }

    /* File uploader */

    [data-testid="stFileUploader"] {
        background-color: white;
        border: 1px dashed #A88D72;
        border-radius: 14px;
        padding: 15px;
    }

    /* Metrics */

    [data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #E7DED2;
        border-radius: 13px;
        padding: 18px;
    }

    [data-testid="stMetricValue"] {
        color: #A88D72;
        font-weight: 700;
    }

    /* Progress bar */

    [data-testid="stProgressBar"] > div {
        background-color: #E9DCCB;
        border-radius: 20px;
    }

    [data-testid="stProgressBar"] > div > div {
        background-color: #A88D72;
        border-radius: 20px;
    }

    /* Alerts */

    [data-testid="stAlert"] {
        border-radius: 12px;
        border: 1px solid #E7DED2;
    }

    /* Dividers */

    hr {
        border-color: #E7DED2;
    }

    /* Expanders */

    [data-testid="stExpander"] {
        background-color: white;
        border: 1px solid #E7DED2;
        border-radius: 12px;
    }

    /* Radio */

    [data-testid="stRadio"] {
        color: #493D33;
    }

    /* Header */

    [data-testid="stHeader"] {
        background-color: #FAF9F6;
    }

    /* Custom cards */

    .app-card {
        background-color: white;
        border: 1px solid #E7DED2;
        border-radius: 16px;
        padding: 25px;
        margin-bottom: 15px;
    }

    .hero-card {
        background-color: #F2EADF;
        border: 1px solid #E7DED2;
        border-radius: 20px;
        padding: 35px;
        margin-bottom: 20px;
    }

    .eyebrow {
        color: #A88D72;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    .hero-title {
        color: #493D33;
        font-size: 35px;
        font-weight: 750;
        margin-top: 10px;
        line-height: 1.3;
    }

    .hero-description {
        color: #766657;
        font-size: 16px;
        line-height: 1.7;
        margin-top: 12px;
    }

    .section-label {
        color: #A88D72;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
    }

    </style>
    """)


apply_global_theme()


# ============================================================
# 4. AUTHENTICATION GATE
# ============================================================

if not is_authenticated():

    show_auth_page()

    st.stop()


# ============================================================

# ============================================================
# 5. SESSION INITIALIZATION
# ============================================================

def initialize_session():

    defaults = {
        "screen": 1,
        "minutes_left": None,
        "name": st.session_state.get("user_name", "Candidate"),
        "role": "",
        "resume_text": "",
        "resume_filename": "",
        "questions": [],
        "interview_mode": "",
        "agent_id": None,
        "conversation_text": "",
        "answers": ["", "", ""],
        "results": None,
        "error_message": ""
    }

    for key, value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = value

    # Check video minutes safely
    if st.session_state.minutes_left is None:

        try:
            st.session_state.minutes_left = get_minutes_left()

        except Exception as error:
            print("Video minutes error:", error)
            st.session_state.minutes_left = None


def start_over():

    interview_keys = [
        "screen",
        "minutes_left",
        "name",
        "role",
        "resume_text",
        "resume_filename",
        "questions",
        "interview_mode",
        "agent_id",
        "conversation_text",
        "answers",
        "results",
        "error_message",
        "answer_0",
        "answer_1",
        "answer_2"
    ]

    for key in interview_keys:
        st.session_state.pop(key, None)

    initialize_session()

    st.rerun()


# Always initialize before accessing session variables
initialize_session()



# ============================================================
# 6. GENERAL HELPER FUNCTIONS
# ============================================================

def show_header():

    render_html("""
    <div style="padding: 10px 0 20px 0;">

        <div class="eyebrow">
            YOUR PERSONAL AI CAREER PARTNER
        </div>

        <div class="hero-title">
            AI Interviewer
        </div>

        <div class="hero-description">
            Practice smarter. Interview confidently.
            Grow professionally.
        </div>

    </div>
    """)

    st.divider()


def show_error():

    if st.session_state.error_message:

        st.error(st.session_state.error_message)


def show_progress():

    labels = [
        "Welcome",
        "Job role",
        "Resume",
        "Interview type",
        "Interview",
        "Scoring",
        "Results"
    ]

    current = min(st.session_state.screen, 7)

    render_html(
        f'<div class="section-label">'
        f'YOUR INTERVIEW JOURNEY · STEP {current} OF 7'
        f'</div>'
    )

    st.progress(current / 7)

    st.caption(labels[current - 1])


def go_to_screen(number):

    st.session_state.screen = number

    st.session_state.error_message = ""

    st.rerun()


def build_text_transcript(answers):

    lines = []

    for index, question in enumerate(
        st.session_state.questions
    ):

        lines.append(f"Interviewer: {question}")

        answer = answers[index].strip()

        if answer:

            lines.append(f"Candidate: {answer}")

        else:

            lines.append("Candidate: No answer provided.")

    return "\n".join(lines)


def generate_scorecard():

    try:

        with st.spinner(
            "AI is evaluating your interview answers..."
        ):

            results = score_interview(
                st.session_state.role,
                st.session_state.resume_text,
                st.session_state.questions,
                st.session_state.conversation_text
            )

        st.session_state.results = results

        st.session_state.screen = 7

        st.session_state.error_message = ""

        st.rerun()

    except Exception as error:

        st.session_state.error_message = str(error)


# ============================================================
# 7. SIDEBAR
# ============================================================

with st.sidebar:

    render_html("""
    <div style="
        padding: 10px 0 15px 0;
        color: #493D33;
        font-size: 21px;
        font-weight: 750;
    ">
        🎙️ AI Interviewer
    </div>

    <div class="section-label">
        YOUR WORKSPACE
    </div>
    """)

    st.divider()

    st.markdown("**Your account**")

    st.write(
        f"👤 {st.session_state.get('user_name', 'Candidate')}"
    )

    st.caption(
        st.session_state.get("user_email", "")
    )

    st.divider()

    if st.session_state.screen > 1:

        st.markdown("**Current interview**")

        st.caption(
            f"Candidate: {st.session_state.name}"
        )

        st.caption(
            f"Role: {st.session_state.role}"
        )

        st.divider()

        if st.button(
            "↻ Start new interview",
            use_container_width=True
        ):

            start_over()

    if st.button(
        "Log out",
        use_container_width=True
    ):

        sign_out()

    st.divider()

    st.caption("Powered by AI")


# ============================================================
# 8. MAIN HEADER AND PROGRESS
# ============================================================

show_header()

show_progress()

show_error()


# ============================================================
# SCREEN 1 — WELCOME
# ============================================================

if st.session_state.screen == 1:

    render_html("""
    <div class="hero-card">

        <div class="eyebrow">
            WELCOME TO YOUR INTERVIEW STUDIO
        </div>

        <div class="hero-title">
            Your next opportunity starts here.
        </div>

        <div class="hero-description">
            Prepare for real-world interviews with personalized
            AI questions, interactive practice and detailed
            performance feedback.
        </div>

    </div>
    """)

    st.subheader("Let's get started")

    st.write(
        "First, what should we call you?"
    )

    name = st.text_input(
        "Your name",
        value=st.session_state.name,
        max_chars=40,
        placeholder="Enter your name"
    )

    if st.session_state.minutes_left is None:

        st.info(
            "Video minutes could not be checked. "
            "You can still try video mode."
        )

    else:

        st.caption(
            f"Remaining free video minutes: "
            f"{st.session_state.minutes_left}"
        )

    if st.button(
        "Continue →",
        type="primary",
        use_container_width=True
    ):

        name = clean_one_line(name, 40)

        if not name:

            st.error("Please enter your name.")

        else:

            st.session_state.name = name

            go_to_screen(2)


# ============================================================
# SCREEN 2 — JOB ROLE
# ============================================================

elif st.session_state.screen == 2:

    render_html("""
    <div class="app-card">

        <div class="eyebrow">
            STEP 02 · CAREER DETAILS
        </div>

        <h2>What role are you targeting?</h2>

        <p>
            Tell us which position you are preparing for.
            Our AI will personalize your interview.
        </p>

    </div>
    """)

    role = st.text_input(
        "Job role",
        value=st.session_state.role,
        max_chars=60,
        placeholder="Example: Machine Learning Engineer"
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "← Back",
            use_container_width=True
        ):

            go_to_screen(1)

    with col2:

        if st.button(
            "Continue →",
            type="primary",
            use_container_width=True
        ):

            role = clean_one_line(role, 60)

            if not role:

                st.error("Please enter your job role.")

            else:

                st.session_state.role = role

                go_to_screen(3)


# ============================================================
# SCREEN 3 — RESUME UPLOAD
# ============================================================

elif st.session_state.screen == 3:

    render_html("""
    <div class="app-card">

        <div class="eyebrow">
            STEP 03 · RESUME ANALYSIS
        </div>

        <h2>Let's understand your experience.</h2>

        <p>
            Upload your resume. Our AI will analyze your
            skills, projects and experience to create
            personalized interview questions.
        </p>

    </div>
    """)

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        accept_multiple_files=False
    )

    st.caption(
        "PDF format only · Maximum file size: 5 MB"
    )

    if st.button(
        "Generate interview questions →",
        type="primary",
        use_container_width=True
    ):

        if uploaded_file is None:

            st.error("Please upload your resume first.")

        elif uploaded_file.size > 5 * 1024 * 1024:

            st.error("Your resume must be smaller than 5 MB.")

        else:

            try:

                with st.spinner("Analyzing your resume..."):

                    resume_text = read_resume(uploaded_file)

                st.session_state.resume_text = resume_text

                st.session_state.resume_filename = uploaded_file.name

                with st.spinner(
                    "Preparing your personalized questions..."
                ):

                    questions = make_questions(
                        st.session_state.role,
                        resume_text
                    )

                if not questions or len(questions) != 3:

                    raise ValueError(
                        "AI did not generate exactly three questions. "
                        "Please try again."
                    )

                st.session_state.questions = questions

                go_to_screen(4)

            except Exception as error:

                st.session_state.error_message = str(error)

                st.rerun()


# ============================================================
# SCREEN 4 — INTERVIEW MODE
# ============================================================

elif st.session_state.screen == 4:

    render_html("""
    <div class="app-card">

        <div class="eyebrow">
            STEP 04 · CHOOSE YOUR EXPERIENCE
        </div>

        <h2>How would you like to practice?</h2>

        <p>
            Select a video conversation or a text-based
            interview. Both use your three personalized questions.
        </p>

    </div>
    """)

    st.markdown("### 🎥 Video interview")

    st.write(
        "Experience a live practice interview with your "
        "virtual AI interviewer."
    )

    video_disabled = (
        st.session_state.minutes_left is not None
        and st.session_state.minutes_left < 2
    )

    if video_disabled:

        st.warning(E9)

    if st.button(
        "Start video interview",
        disabled=video_disabled,
        type="primary",
        use_container_width=True
    ):

        try:

            with st.spinner(
                "Preparing your video interviewer..."
            ):

                agent_id = create_interviewer(
                    st.session_state.name,
                    st.session_state.role,
                    st.session_state.questions
                )

            st.session_state.agent_id = agent_id

            st.session_state.interview_mode = "video"

            go_to_screen(5)

        except Exception as error:

            st.session_state.error_message = str(error)

            st.rerun()

    st.divider()

    st.markdown("### 💬 Text interview")

    st.write(
        "Answer each question at your own pace by typing."
    )

    if st.button(
        "Start text interview",
        use_container_width=True
    ):

        st.session_state.interview_mode = "text"

        go_to_screen(5)

    st.divider()

    if st.button(
        "← Back",
        use_container_width=True
    ):

        go_to_screen(3)


# ============================================================
# SCREEN 5 — INTERVIEW
# ============================================================

elif st.session_state.screen == 5:

    render_html("""
    <div class="app-card">

        <div class="eyebrow">
            STEP 05 · INTERVIEW IN PROGRESS
        </div>

        <h2>Your interview workspace</h2>

        <p>
            Stay focused, take your time and give your best answers.
        </p>

    </div>
    """)

    # VIDEO INTERVIEW

    if st.session_state.interview_mode == "video":

        st.write(
            "Allow camera and microphone access when your "
            "browser requests permission."
        )

        agent_url = (
            f"https://bey.chat/{st.session_state.agent_id}"
        )

        st.link_button(
            "Open video interview in a new tab",
            agent_url,
            use_container_width=True
        )

        components.iframe(
            agent_url,
            height=620,
            scrolling=True
        )

        st.info(
            "Complete your interview before submitting."
        )

        if st.button(
            "Finish interview and submit",
            type="primary",
            use_container_width=True
        ):

            try:

                with st.spinner(
                    "Retrieving your interview transcript..."
                ):

                    conversation = get_conversation_text(
                        st.session_state.agent_id
                    )

                st.session_state.conversation_text = conversation

                go_to_screen(6)

            except Exception as error:

                st.session_state.error_message = str(error)

                st.rerun()

        if st.session_state.error_message == E12:

            if st.button(
                "Try retrieving transcript again"
            ):

                st.session_state.error_message = ""

                try:

                    with st.spinner("Trying again..."):

                        conversation = get_conversation_text(
                            st.session_state.agent_id
                        )

                    st.session_state.conversation_text = conversation

                    go_to_screen(6)

                except Exception as error:

                    st.session_state.error_message = str(error)

                    st.rerun()

        if st.session_state.error_message == E13:

            st.warning(
                "No candidate answers were found in the video transcript."
            )

            if st.button("Switch to text interview"):

                st.session_state.interview_mode = "text"

                st.session_state.error_message = ""

                go_to_screen(5)

    # TEXT INTERVIEW

    elif st.session_state.interview_mode == "text":

        st.write(
            "Answer each question in your own words."
        )

        answers = []

        for index, question in enumerate(
            st.session_state.questions
        ):

            with st.container(border=True):

                st.markdown(
                    f"### Question {index + 1}"
                )

                st.write(question)

                answer = st.text_area(
                    f"Your answer {index + 1}",
                    value=st.session_state.answers[index],
                    key=f"answer_{index}",
                    height=150,
                    placeholder="Write your answer here..."
                )

                answers.append(answer)

        if st.button(
            "Submit interview →",
            type="primary",
            use_container_width=True
        ):

            if not any(
                answer.strip() for answer in answers
            ):

                st.error(
                    "Please answer at least one question."
                )

            else:

                st.session_state.answers = answers

                st.session_state.conversation_text = (
                    build_text_transcript(answers)
                )

                go_to_screen(6)


# ============================================================
# SCREEN 6 — AI SCORING
# ============================================================

elif st.session_state.screen == 6:

    render_html("""
    <div class="app-card">

        <div class="eyebrow">
            STEP 06 · AI PERFORMANCE ANALYSIS
        </div>

        <h2>Your interview is submitted!</h2>

        <p>
            Our AI will evaluate your answers based on
            relevance, answer quality, technical understanding
            and your resume.
        </p>

    </div>
    """)

    st.info(
        "Your personalized interview report is being prepared."
    )

    if st.button(
        "Generate my scorecard →",
        type="primary",
        use_container_width=True
    ):

        generate_scorecard()

    if st.session_state.error_message:

        st.error(st.session_state.error_message)

        if st.button(
            "Try scoring again",
            use_container_width=True
        ):

            st.session_state.error_message = ""

            generate_scorecard()


# ============================================================
# SCREEN 7 — FINAL SCORECARD
# ============================================================

elif st.session_state.screen == 7:

    results = st.session_state.results

    if results is None:

        st.error(
            "Your scorecard is unavailable. Please start over."
        )

    else:

        render_html("""
        <div class="app-card">

            <div class="eyebrow">
                YOUR PERSONALIZED PERFORMANCE REPORT
            </div>

            <h2>Interview completed!</h2>

            <p>
                Here's your performance analysis and
                recommendations for your next interview.
            </p>

        </div>
        """)

        interview_score = results["interview_score"]

        resume_fit = results["resume_fit_percent"]

        # Overall scores

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Interview score",
                f"{interview_score}/100"
            )

            st.progress(interview_score / 100)

        with col2:

            st.metric(
                "Resume fit",
                f"{resume_fit}%"
            )

            st.progress(resume_fit / 100)

        st.divider()

        st.markdown("### Question-by-question evaluation")

        for index, answer in enumerate(
            results["answers"]
        ):

            with st.container(border=True):

                st.markdown(
                    f"#### Question {index + 1}"
                )

                st.write(
                    st.session_state.questions[index]
                )

                st.metric(
                    "Answer score",
                    f"{answer['score']}/10"
                )

                st.write("**Feedback**")

                st.write(answer["summary"])

                st.write("**Missing points**")

                if answer["missing"]:

                    for point in answer["missing"]:

                        st.write(f"- {point}")

                else:

                    st.write(
                        "No major missing points identified."
                    )

        st.divider()

        st.markdown("### Skills to improve")

        if results["missing_skills"]:

            for skill in results["missing_skills"]:

                st.write(f"- {skill}")

        else:

            st.success("No major missing skills identified.")

        st.divider()

        st.markdown("### Recommended project")

        st.info(results["project_idea"])

        st.divider()

        st.success(
            "Your interview evaluation is complete!"
        )

        if st.button(
            "Start a new interview",
            type="primary",
            use_container_width=True
        ):

            start_over()


# ============================================================
# END OF APPLICATION
# ============================================================
