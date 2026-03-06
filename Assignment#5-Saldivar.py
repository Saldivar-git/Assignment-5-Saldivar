import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="ICS Skill Planner", layout="wide")

st.sidebar.title("ICS Navigation")
page = st.sidebar.radio("Go to", ["Home", "Skill Planner", "Lab Dashboard", "About"])


if page == "Home":

    st.title("ICS-01-401A Skill Planner")

    st.info("Plan your learning for Networking, Programming, and Graphic Design.")

    name = st.text_input("Enter your Name")

    course = st.selectbox(
        "Select Focus Area",
        ["Networking", "Programming", "Graphic Design"]
    )

    date = st.date_input("Select Study Date")

    if st.button("Start Planning"):
        st.success(f"Welcome {name}! Let's improve your {course} skills today.")


elif page == "Skill Planner":

    st.title("ICS-01-401A Study Planner")

    subjects = st.multiselect(
        "Select Subjects",
        ["Computer Networking", "Python Programming", "Web Development", "Graphic Design"]
    )

    hours = st.slider("Study Hours", 1, 8)

    difficulty = st.selectbox(
        "Difficulty Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    focus = st.slider("Focus Level (%)", 1, 100)

    study_time = st.time_input("Preferred Study Time")

    notes = st.text_area("Lab Notes")

    reminder = st.checkbox("Enable Study Reminder")

    if st.button("Generate Study Plan"):

        data = {
            "Subject": subjects,
            "Planned Study Hours": [hours]*len(subjects)
        }

        df = pd.DataFrame(data)

        st.subheader("📋 Your Study Plan")
        st.table(df)

        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)

        st.success("Study Plan Created!")

elif page == "Lab Dashboard":

    st.title("ICS-01-401A Lab Dashboard")

    programming_lang = st.selectbox(
        "Programming Language Practiced",
        ["Python", "Java", "C#", "JavaScript"]
    )

    networking_topic = st.selectbox(
        "Networking Topic",
        ["OSI Model", "IP Addressing", "Routing", "Network Topology"]
    )

    design_tool = st.selectbox(
        "Design Tool Used",
        ["Photoshop", "Illustrator", "Figma", "Canva"]
    )

    productivity_score = 80

    st.metric("Productivity Score", productivity_score)

    chart_data = pd.DataFrame({
        "Skills":[5,3,4],
        "Category":["Programming","Networking","Design"]
    })

    st.bar_chart(chart_data)

    with st.expander("💡 ICS Study Tips"):
        st.write("""
        - Practice coding every day.
        - Build small networking labs using Packet Tracer.
        - Improve design skills through UI projects.
        """)


elif page == "About":

    st.title("About This App")

    st.write("""
    **Use Case:**  
    This app helps us ICS students plan study sessions for specific subjects such as Networking, Programming, and Graphic Design.

    **Target Users:**  
    Information and Computer Science (ICS) students like me.

    **Inputs Collected:**  
    Name, subjects, study hours, difficulty level, programming language, networking topic, and design tools.

    **Outputs Displayed:**  
    Study plan tables, productivity scores, and skill charts.
    """)