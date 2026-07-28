import streamlit as st
from user_manager import (get_profiles,create_profile,delete_profile,profile_exists,)
from game_screen import start_game
from report_generator import generate_report
from ai_coach import generate_feedback
from history_manager import save_session

# Page Configuration
st.set_page_config(page_title="MorsePlay",page_icon="🧠",layout="wide")
st.title("🧠 MorsePlay")
st.markdown("### AI-Based Interactive Game for Morse Code Learning and Cognitive Training")
st.divider()

# Sidebar
st.sidebar.title("⚙️ Profile Management")
profiles = get_profiles()

# Create Profile
st.sidebar.subheader("➕ Create Profile")
new_profile = st.sidebar.text_input("Profile Name")

if st.sidebar.button("Create Profile"):
    if new_profile.strip() == "":
        st.sidebar.error("Please enter a profile name.")
    elif profile_exists(new_profile):
        st.sidebar.warning("Profile already exists.")
    else:
        create_profile(new_profile)
        st.sidebar.success("Profile created successfully.")
        st.rerun()
profiles = get_profiles()

# Delete Profile
st.sidebar.subheader("🗑 Delete Profile")
if profiles:
    delete_choice = st.sidebar.selectbox("Select Profile",profiles,key="delete")
    if st.sidebar.button("Delete Profile"):
        #import os
        #print("Current working directory:", os.getcwd())
        if delete_profile(delete_choice):
            st.sidebar.success("Profile deleted.")
            st.rerun()
        else:
            st.sidebar.error("Unable to delete profile.")

# Main Area
st.header("🎮 Start Game")
profiles = get_profiles()
if not profiles:
    st.warning("Create a profile before starting the game.")
else:
    selected_profile = st.selectbox("Select Player",profiles,key="play")
    # Clear previous player's results when a different player is selected
    if st.session_state.get("current_player") != selected_profile:
        st.session_state["current_player"] = selected_profile

        for key in ["game_result", "report_path", "report_text", "feedback"]:
            st.session_state.pop(key, None)
    if st.button("▶ Start Game", use_container_width=True):
        st.info("Launching Pygame...")
        result = start_game(selected_profile)
        st.session_state["game_result"] = result
        #st.success("Game Finished Successfully!")

        # Metrics
        #col1, col2 = st.columns(2)
        #with col1:
            #st.metric("Final Score",result["score"])

        #with col2:
            #st.metric("Attempts",len(result["logs"]))

        # Report Generation
        report_path = generate_report(result["profile"],result["logs"],result["score"])
        with open(report_path, "r", encoding="utf-8") as f:
            report_text = f.read()

        st.session_state["report_path"] = report_path
        st.session_state["report_text"] = report_text

        try:
            feedback = generate_feedback(result["profile"],result["logs"],result["score"])
            st.session_state["feedback"] = feedback
        except Exception as e:
            st.error("Unable to generate AI feedback.")
            st.code(str(e))
    if "game_result" in st.session_state:
        result = st.session_state["game_result"]
        report_text = st.session_state["report_text"]
        report_path = st.session_state["report_path"]
        feedback = st.session_state["feedback"]
        st.success("Game Finished Successfully!")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Final Score", result["score"])
        with col2:
            st.metric("Attempts", len(result["logs"]))
        with st.expander("📄 View Session Report", expanded=False):
            summary = report_text.split("Letter")[0]
            st.text(summary)
            st.subheader("📊 Session Details")
            st.dataframe(result["logs"], use_container_width=True)

        st.download_button(
            label="📄 Download Report",
            data=report_text,
            file_name=report_path.split("\\")[-1],
            mime="text/plain",
            key="download_report"
        )

        st.subheader("🤖 AI Coach")
        #st.write(feedback)
        with st.container(border=True):
            st.markdown(feedback)