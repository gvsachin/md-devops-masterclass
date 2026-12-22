import streamlit as st
import sqlite3
import re
import csv
import io
from datetime import datetime

# -----------------------------------
# PAGE CONFIGURATION BY SACHIN
# -----------------------------------
st.set_page_config(
    page_title="MicroDegree | Student Portal",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

DB_NAME = "registrations.db"

# -----------------------------------
# DATABASE
# -----------------------------------
def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT NOT NULL,
                college TEXT NOT NULL,
                course TEXT NOT NULL,
                registered_at TEXT NOT NULL
            )
        """)

def save_registration(name, email, phone, college, course):
    try:
        with sqlite3.connect(DB_NAME) as conn:
            conn.execute("""
                INSERT INTO students
                (full_name, email, phone, college, course, registered_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                name, email, phone, college, course,
                datetime.now().isoformat(timespec="seconds")
            ))
        return True, "Registration successful!"

    except sqlite3.IntegrityError:
        return False, "This email is already registered."

    except sqlite3.Error:
        return False, "Something went wrong. Please try again."

init_db()

# -----------------------------------
# CUSTOM CSS
# -----------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 5% 5%, #182b59 0%, transparent 38%),
        radial-gradient(ellipse at 95% 85%, #15284e 0%, transparent 35%),
        #080d1c;
    color: white;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.brand {
    font-size: 28px;
    font-weight: 900;
    letter-spacing: 1px;
    color: #ffffff;
}

.brand span {
    color: #60a5fa;
}

.hero {
    padding: 65px 20px 35px;
    text-align: center;
}

.hero h1 {
    font-size: clamp(35px, 6vw, 65px);
    line-height: 1.12;
    font-weight: 900;
    color: white;
    margin-bottom: 18px;
}

.hero h1 span {
    background: linear-gradient(90deg,#60a5fa,#a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #aab8d1;
    font-size: 17px;
}

.tag {
    display: inline-block;
    border: 1px solid #31558e;
    color: #93c5fd;
    background: #172a4b;
    padding: 8px 17px;
    border-radius: 30px;
    font-size: 12px;
    font-weight: 700;
    margin-bottom: 20px;
}

.panel {
    background: rgba(19, 31, 57, 0.92);
    border: 1px solid #283c60;
    border-radius: 22px;
    padding: 27px;
    margin: 12px 0;
}

.panel h2 {
    color: white;
    font-size: 25px;
}

.muted {
    color: #9eacc5;
}

.success-panel {
    text-align: center;
    padding: 38px 20px;
    background: linear-gradient(145deg,#123b36,#102b36);
    border: 1px solid #287b64;
    border-radius: 22px;
    margin: 20px 0;
}

.success-panel h1 {
    font-size: clamp(30px,5vw,48px);
    color: #86efac;
    font-weight: 900;
}

.success-panel p {
    color: #d1fae5;
    font-size: 16px;
}

.stTextInput input, .stSelectbox div[data-baseweb="select"] {
    background-color: #101d35;
    color: white;
    border-radius: 10px;
}

.stTextInput label, .stSelectbox label {
    color: #dce7fa !important;
    font-weight: 600;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg,#2563eb,#7c3aed);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 14px 20px;
    font-weight: 800;
    width: 100%;
    min-height: 48px;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    border: 1px solid #93c5fd;
    color: white;
    transform: translateY(-2px);
}

div[data-testid="stForm"] {
    background: #111e36;
    border: 1px solid #314568;
    border-radius: 18px;
    padding: 22px;
}

.video-heading {
    color: white;
    font-weight: 800;
    font-size: 25px;
    margin-top: 35px;
}

.footer {
    border-top: 1px solid #273751;
    padding-top: 25px;
    text-align: center;
    color: #899bb8;
    margin-top: 55px;
    font-size: 13px;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

@media(max-width: 600px) {
    .hero {
        padding: 35px 5px 20px;
    }
    .panel {
        padding: 18px;
    }
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------
# HEADER
# -----------------------------------
st.markdown("""
<div class="brand">
    MICRO<span>DEGREE</span> 🚀
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="tag">✦ YOUR FUTURE STARTS HERE ✦</div>
    <h1>Learn. Build. <span>Unlock.</span></h1>
    <p>
       Join the MicroDegree learning community and
       unlock exciting projects to build your future.
    </p>
</div>
""", unsafe_allow_html=True)

# -----------------------------------
# SESSION STATE
# -----------------------------------
if "registered_student" not in st.session_state:
    st.session_state.registered_student = None

# -----------------------------------
# REGISTRATION FORM
# -----------------------------------
if st.session_state.registered_student is None:

    left, right = st.columns(
        [1.05, 0.95],
        gap="large"
    )

    with left:
        st.markdown("""
        <div class="panel">
            <h2>🎓 Welcome, Future Innovator!</h2>
            <p class="muted">
                Your journey from learning to building starts here.
                Register with your details and get access to
                exciting learning resources.
            </p>
            <br>
            <h3>✨ What awaits you?</h3>
            <p>🚀 Exciting project resources</p>
            <p>📚 Learning videos and tutorials</p>
            <p>💡 Practical skill development</p>
            <p>🏆 A chance to build your portfolio</p>
            <br>
            <p class="muted">
                Fill in your registration details to get started.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="panel">
            <h3>💙 Learn with MicroDegree</h3>
            <p class="muted">
                Turn your knowledge into real-world projects.
                Your next big opportunity starts with one step.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="panel">
            <h2>📝 Student Registration</h2>
            <p class="muted">
                Enter your details below.
            </p>
        </div>
        """, unsafe_allow_html=True)

        with st.form("registration_form", clear_on_submit=False):

            full_name = st.text_input(
                "Full Name *",
                placeholder="Enter your full name"
            )

            email = st.text_input(
                "Email Address *",
                placeholder="example@gmail.com"
            )

            phone = st.text_input(
                "Mobile Number *",
                placeholder="+91 9876543210"
            )

            college = st.text_input(
                "College / Institution *",
                placeholder="Enter your college name"
            )

            course = st.selectbox(
                "Select Your Course *",
                [
                    "Choose your course",
                    "Python Programming",
                    "Full Stack Development",
                    "Data Science",
                    "Artificial Intelligence",
                    "Machine Learning",
                    "Web Development",
                    "Cloud Computing",
                    "Other"
                ]
            )

            agree = st.checkbox(
                "I agree to share my registration details with MicroDegree."
            )

            submitted = st.form_submit_button(
                "🚀 REGISTER & UNLOCK PROJECTS"
            )

        if submitted:

            errors = []

            if len(full_name.strip()) < 2:
                errors.append("Please enter your full name.")

            if not re.match(
                r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$",
                email.strip()
            ):
                errors.append("Please enter a valid email address.")

            digits = re.sub(r"\D", "", phone)

            if not 10 <= len(digits) <= 15:
                errors.append("Please enter a valid mobile number.")

            if not college.strip():
                errors.append("Please enter your college name.")

            if course == "Choose your course":
                errors.append("Please select your course.")

            if not agree:
                errors.append("Please accept the registration consent.")

            if errors:
                for error in errors:
                    st.error(error)

            else:
                success, message = save_registration(
                    full_name.strip(),
                    email.strip().lower(),
                    phone.strip(),
                    college.strip(),
                    course
                )

                if success:
                    st.session_state.registered_student = {
                        "name": full_name.strip(),
                        "email": email.strip().lower(),
                        "phone": phone.strip(),
                        "college": college.strip(),
                        "course": course
                    }
                    st.rerun()
                else:
                    st.error(message)

# -----------------------------------
# PROJECT UNLOCKED SCREEN
# -----------------------------------
else:

    student = st.session_state.registered_student

    st.balloons()

    st.markdown(f"""
    <div class="success-panel">
        <div style="font-size:65px;">🎉</div>
        <h1>Congratulations, {student['name']}!</h1>
        <h2 style="color:white;">
            YOU'VE UNLOCKED EXCITING PROJECTS!
        </h2>
        <p>
            Welcome to the MicroDegree learning community.
            Your journey to becoming a skilled developer begins now!
        </p>
        <div style="font-size:38px;margin-top:15px;">
            🚀 💻 🏆
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🎓 Your Registration Summary")

    a, b = st.columns(2)

    with a:
        st.markdown("**Student Name**")
        st.write(student["name"])
        st.markdown("**Email Address**")
        st.write(student["email"])
        st.markdown("**College**")
        st.write(student["college"])

    with b:
        st.markdown("**Mobile Number**")
        st.write(student["phone"])
        st.markdown("**Selected Course**")
        st.write(student["course"])
        st.markdown("**Registration Status**")
        st.success("Successfully Registered")

    # Download registration confirmation
    csv_buffer = io.StringIO()
    writer = csv.DictWriter(
        csv_buffer,
        fieldnames=student.keys()
    )
    writer.writeheader()
    writer.writerow(student)

    st.download_button(
        "📥 Download My Registration Details",
        data=csv_buffer.getvalue(),
        file_name="microdegree_registration.csv",
        mime="text/csv",
        width="stretch"
    )

    st.markdown("---")

    st.markdown(
        '<div class="video-heading">🔥 Your Learning Resources</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Start exploring these MicroDegree learning resources "
        "and take your skills to the next level."
    )

    video1, video2 = st.columns(2, gap="large")

    with video1:
        st.markdown("#### 🎬 Learning Video 01")
        st.video("https://youtu.be/epRCCsUvJN8")
        st.caption("MicroDegree learning resource")

    with video2:
        st.markdown("#### 🎬 Learning Video 02")
        st.video("https://youtu.be/m3YFGPoefeM")
        st.caption("MicroDegree learning resource")

    st.markdown("""
    <div class="panel">
        <h2>📺 Explore More MicroDegree Videos</h2>
        <p class="muted">
            Discover more tutorials, learning content,
            and educational resources.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "▶ Explore MicroDegree YouTube Channel",
        "https://www.youtube.com/@MicroDegree/videos",
        width="stretch"
    )

    st.markdown("---")

    if st.button("🏠 Back to Registration"):
        st.session_state.registered_student = None
        st.rerun()

# -----------------------------------
# FOOTER
# -----------------------------------
st.markdown("""
<div class="footer">
    <h3 style="color:#93c5fd;">MICRODEGREE 🚀</h3>
    Empowering learners through technology and innovation.
    <br><br>
    © 2026 MicroDegree. All rights reserved.
</div>
""", unsafe_allow_html=True)