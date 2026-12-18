
import streamlit as st
from pymongo import MongoClient, ASCENDING
from pymongo.errors import DuplicateKeyError, PyMongoError
import bcrypt

from utils import get_key


# ============================================================
# 1. MONGODB CONNECTION
# ============================================================

def get_users_collection():
    if "mongo_users_collection" not in st.session_state:
        mongo_uri = get_key("MONGODB_URI")
        database_name = get_key("MONGODB_DATABASE")

        if not mongo_uri or not database_name:
            raise ValueError("MongoDB settings are missing from .env")

        client = MongoClient(
            mongo_uri,
            serverSelectionTimeoutMS=5000
        )

        # Check that MongoDB is available
        client.admin.command("ping")

        database = client[database_name]
        collection = database["users"]

        # Prevent duplicate email accounts
        collection.create_index(
            [("email", ASCENDING)],
            unique=True
        )

        st.session_state.mongo_client = client
        st.session_state.mongo_users_collection = collection

    return st.session_state.mongo_users_collection


# ============================================================
# 2. SIGN UP
# ============================================================

def sign_up(name, email, password):
    try:
        name = name.strip()
        email = email.strip().lower()

        if not name or not email or not password:
            return False, "Please fill in all fields."

        if len(password.encode("utf-8")) > 72:
            return False, "Password must not exceed 72 bytes."

        if len(password) < 8:
            return False, "Password must contain at least 8 characters."

        users = get_users_collection()

        # Hash password before saving
        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        user = {
            "name": name,
            "email": email,
            "password": hashed_password,
        }

        users.insert_one(user)

        # Save login information in Streamlit session
        st.session_state.authenticated = True
        st.session_state.user_id = email
        st.session_state.user_email = email
        st.session_state.user_name = name

        return True, "Account created successfully!"

    except DuplicateKeyError:
        return False, "An account with this email already exists."

    except Exception as error:
        print("MongoDB Sign Up Error:", str(error))
        return False, "Sign up failed. Check your MongoDB connection."


# ============================================================
# 3. SIGN IN
# ============================================================

def sign_in(email, password):
    try:
        email = email.strip().lower()

        if not email or not password:
            return False, "Please enter your email and password."

        users = get_users_collection()

        user = users.find_one({"email": email})

        if not user:
            return False, "Invalid email or password."

        password_matches = bcrypt.checkpw(
            password.encode("utf-8"),
            user["password"]
        )

        if not password_matches:
            return False, "Invalid email or password."

        st.session_state.authenticated = True
        st.session_state.user_id = str(user["_id"])
        st.session_state.user_email = user["email"]
        st.session_state.user_name = user["name"]

        return True, "Welcome back!"

    except Exception as error:
        print("MongoDB Sign In Error:", str(error))
        return False, "Sign in failed. Check your MongoDB connection."


# ============================================================
# 4. SIGN OUT
# ============================================================

def sign_out():
    keys_to_clear = [
        "authenticated",
        "user_id",
        "user_email",
        "user_name",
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
        "mongo_client",
        "mongo_users_collection",
    ]

    for key in keys_to_clear:
        st.session_state.pop(key, None)

    st.rerun()


# ============================================================
# 5. CHECK LOGIN STATUS
# ============================================================

def is_authenticated():
    return st.session_state.get("authenticated", False)
