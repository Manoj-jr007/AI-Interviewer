
import streamlit as st

from auth import sign_up, sign_in


# ============================================================
# AI INTERVIEWER — AUTHENTICATION PAGE
# PREMIUM WARM WHITE + SANDAL WEBSITE DESIGN
# ============================================================

def show_auth_page():

    # ========================================================
    # GLOBAL WEBSITE CSS
    # ========================================================

    st.markdown("""
    <style>

    /* ------------------------------------------------------
       WEBSITE COLORS
    ------------------------------------------------------ */

    :root {
        --warm-white: #FAF9F6;
        --soft-sandal: #F0E5D6;
        --light-beige: #E9DCCB;
        --sandal: #A88D72;
        --dark-brown: #3F332A;
        --muted-brown: #665647;
        --border-color: #E7DED2;
    }

    /* ------------------------------------------------------
       MAIN WEBSITE BACKGROUND
    ------------------------------------------------------ */

    .stApp {
        background-color: var(--warm-white);
        color: var(--dark-brown);
    }

    [data-testid="stMain"] {
        background-color: var(--warm-white);
    }

    /* Full width page */

    [data-testid="stMainBlockContainer"] {
        width: 100% !important;
        max-width: 100% !important;
        padding: 25px 4vw 55px 4vw !important;
        box-sizing: border-box;
    }

    /* Hide sidebar on authentication page */

    [data-testid="stSidebar"] {
        display: none;
    }

    /* ------------------------------------------------------
       TYPOGRAPHY
    ------------------------------------------------------ */

    h1, h2, h3, h4 {
        color: var(--dark-brown) !important;
    }

    p {
        color: var(--muted-brown);
    }

    /* ------------------------------------------------------
       FULL WIDTH HERO BANNER
    ------------------------------------------------------ */

    .hero-banner {
        width: 100%;
        min-height: 290px;
        box-sizing: border-box;

        padding: clamp(35px, 5vw, 75px);

        margin-bottom: 40px;

        border-radius: 24px;
        border: 1px solid var(--border-color);

        background:
            linear-gradient(
                110deg,
                #EFE2D1 0%,
                #F5EEE5 48%,
                #FAF9F6 100%
            );

        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    /* Top branding text */

    .hero-label {
        color: #80664F;

        font-size: clamp(13px, 1.15vw, 16px);

        font-weight: 700;

        letter-spacing: 3px;

        line-height: 1.6;

        margin-bottom: 18px;
    }

    /* Main AI Interviewer heading */

    .hero-title {
        color: #3F332A;

        font-size: clamp(42px, 5.2vw, 76px);

        font-weight: 750;

        letter-spacing: -2.5px;

        line-height: 1.15;

        margin: 0 0 20px 0;
    }

    /* Description */

    .hero-description {
        color: #665647;

        font-size: clamp(17px, 1.6vw, 23px);

        font-weight: 500;

        line-height: 1.8;

        max-width: 900px;

        margin: 0;
    }

    /* ------------------------------------------------------
       AUTHENTICATION SECTION
    ------------------------------------------------------ */

    .auth-heading {
        color: #493D33;
        font-size: 30px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
    }

    .auth-description {
        color: #766657;
        font-size: 15px;
        text-align: center;
        margin-bottom: 20px;
    }

    /* Form card */

    [data-testid="stForm"] {
        background-color: #FFFFFF;

        border: 1px solid #E7DED2;

        border-radius: 18px;

        padding: 25px;

        box-shadow: 0 5px 20px rgba(73, 61, 51, 0.04);
    }

    /* ------------------------------------------------------
       INPUT FIELDS
    ------------------------------------------------------ */

    .stTextInput label {
        color: #493D33 !important;
        font-weight: 600 !important;
    }

    .stTextInput input {
        background-color: #FFFFFF !important;

        color: #493D33 !important;

        border: 1px solid #E3D8CB !important;

        border-radius: 10px !important;

        min-height: 48px;

        font-size: 15px;
    }

    .stTextInput input:focus {
        border-color: #A88D72 !important;

        box-shadow: 0 0 0 1px #A88D72 !important;
    }

    .stTextInput input::placeholder {
        color: #A69A8E !important;
    }

    /* ------------------------------------------------------
       SIGN IN / SIGN UP BUTTONS
    ------------------------------------------------------ */

    .stFormSubmitButton button {
        background-color: #A88D72 !important;

        color: #FFFFFF !important;

        border: 1px solid #A88D72 !important;

        border-radius: 10px !important;

        min-height: 49px;

        font-size: 15px;

        font-weight: 700;

        transition: all 0.2s ease;
    }

    .stFormSubmitButton button:hover {
        background-color: #493D33 !important;

        color: #FFFFFF !important;

        border-color: #493D33 !important;
    }

    /* ------------------------------------------------------
       AUTHENTICATION RADIO SELECTOR
    ------------------------------------------------------ */

    [data-testid="stRadio"] label {
        color: #493D33 !important;
        font-weight: 600 !important;
    }

    [data-testid="stRadio"] > div {
        justify-content: center;
    }

    /* ------------------------------------------------------
       CAPTIONS AND ALERTS
    ------------------------------------------------------ */

    [data-testid="stCaptionContainer"] {
        color: #766657;
    }

    [data-testid="stAlert"] {
        border-radius: 10px;
    }

    /* ------------------------------------------------------
       FOOTER
    ------------------------------------------------------ */

    .auth-footer {
        color: #8B7560;

        text-align: center;

        font-size: 12px;

        font-weight: 600;

        letter-spacing: 1px;

        margin-top: 30px;
    }

    /* ------------------------------------------------------
       MOBILE RESPONSIVE DESIGN
    ------------------------------------------------------ */

    @media screen and (max-width: 768px) {

        [data-testid="stMainBlockContainer"] {
            padding: 15px 18px 35px 18px !important;
        }

        .hero-banner {
            min-height: 230px;

            padding: 30px 24px;

            border-radius: 17px;

            margin-bottom: 30px;
        }

        .hero-label {
            font-size: 11px;

            letter-spacing: 2px;

            margin-bottom: 14px;
        }

        .hero-title {
            font-size: clamp(36px, 9vw, 48px);

            letter-spacing: -1.5px;

            margin-bottom: 14px;
        }

        .hero-description {
            font-size: 16px;

            line-height: 1.7;
        }

        .auth-heading {
            font-size: 25px;
        }

        [data-testid="stForm"] {
            padding: 18px;
        }
    }

    </style>
    """, unsafe_allow_html=True)

    # ========================================================
    # FULL-WIDTH HERO BANNER
    # ========================================================

    st.html("""
        <section class="hero-banner">

            <div class="hero-label">
                YOUR PERSONAL AI CAREER PARTNER
            </div>

            <div class="hero-title">
                AI Interviewer
            </div>

            <p class="hero-description">
                Practice smarter. Interview confidently.
                Build the career you deserve.
            </p>

        </section>
    """)

    # ========================================================
    # AUTHENTICATION LAYOUT
    # ========================================================

    left, center, right = st.columns(
        [1, 1.15, 1]
    )

    with center:

        # ----------------------------------------------------
        # WELCOME HEADING
        # ----------------------------------------------------

        st.markdown("""
            <div class="auth-heading">
                Welcome
            </div>

            <div class="auth-description">
                Your next opportunity starts here.
            </div>
        """, unsafe_allow_html=True)

        st.write("")

        # ----------------------------------------------------
        # SIGN IN / SIGN UP SELECTOR
        # ----------------------------------------------------

        auth_mode = st.radio(
            "Authentication",
            ["Sign In", "Sign Up"],
            horizontal=True,
            label_visibility="collapsed"
        )

        st.write("")

        # ====================================================
        # SIGN IN
        # ====================================================

        if auth_mode == "Sign In":

            st.markdown("""
                <h3 style="
                    text-align:center;
                    color:#493D33;
                    font-size:25px;
                    font-weight:700;
                ">
                    Welcome back
                </h3>
            """, unsafe_allow_html=True)

            st.caption(
                "Sign in to continue your interview preparation."
            )

            with st.form("signin_form"):

                email = st.text_input(
                    "Email address",
                    placeholder="Enter your email"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                submitted = st.form_submit_button(
                    "Sign In →",
                    use_container_width=True
                )

                if submitted:

                    success, message = sign_in(
                        email,
                        password
                    )

                    if success:

                        st.success(message)

                        st.rerun()

                    else:

                        st.error(message)

        # ====================================================
        # SIGN UP
        # ====================================================

        else:

            st.markdown("""
                <h3 style="
                    text-align:center;
                    color:#493D33;
                    font-size:25px;
                    font-weight:700;
                ">
                    Create your account
                </h3>
            """, unsafe_allow_html=True)

            st.caption(
                "Create your account and start practising."
            )

            with st.form("signup_form"):

                name = st.text_input(
                    "Full name",
                    placeholder="Enter your full name"
                )

                email = st.text_input(
                    "Email address",
                    placeholder="Enter your email"
                )

                password = st.text_input(
                    "Create password",
                    type="password",
                    placeholder="Minimum 8 characters"
                )

                confirm_password = st.text_input(
                    "Confirm password",
                    type="password",
                    placeholder="Re-enter your password"
                )

                submitted = st.form_submit_button(
                    "Create Account →",
                    use_container_width=True
                )

                if submitted:

                    if not name.strip():

                        st.error(
                            "Please enter your full name."
                        )

                    elif (
                        not email.strip()
                        or "@" not in email
                        or "." not in email.split("@")[-1]
                    ):

                        st.error(
                            "Please enter a valid email address."
                        )

                    elif len(password) < 8:

                        st.error(
                            "Password must contain at least 8 characters."
                        )

                    elif password != confirm_password:

                        st.error(
                            "Passwords do not match."
                        )

                    else:

                        success, message = sign_up(
                            name,
                            email,
                            password
                        )

                        if success:

                            st.success(message)

                            st.rerun()

                        else:

                            st.error(message)

        # ====================================================
        # FOOTER
        # ====================================================

        st.html("""
            <div class="auth-footer">
                SECURE AUTHENTICATION · POWERED BY MONGODB
            </div>
        """)
