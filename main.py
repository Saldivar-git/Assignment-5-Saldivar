import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="ICS Skill Planner", layout="wide")

st.sidebar.title("ICS Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "Home",
        "Programming Planner",
        "Networking Planner",
        "Graphic Design Planner",
        "Study Schedule",
        "Lab Dashboard",
        "About"
    ]
)

if page == "Home":

    st.title("ICS-01-401A Skill Planner")

    st.markdown("### Focus: Programming • Networking • Graphic Design")

    st.info("A simple planner designed for ICS students.")

    name = st.text_input("Enter your Name")
    date = st.date_input("Select Study Date")

    if st.button("Start"):
        st.success(f"Welcome {name}! Start planning your study tasks.")

elif page == "Programming Planner":

    st.title("💻 Programming Study Planner")

    language = st.selectbox(
        "Programming Language",
        ["Python", "Java", "JavaScript"]
    )

    hours = st.slider("Coding Practice Hours", 1, 8)

    project = st.text_input("Project or Topic to Practice")

    if st.button("Generate Programming Plan"):

        st.success(f"Practice {language} for {hours} hours.")
        st.info(f"Focus Topic: {project}")

        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)


elif page == "Networking Planner":

    st.title("Networking Study Planner")

    topic = st.selectbox(
        "Networking Topic",
        ["OSI Model", "IP Addressing", "Routing"]
    )

    lab_hours = st.slider("Lab Practice Hours", 1, 8)

    notes = st.text_area("Networking Lab Notes")

    if st.button("Create Networking Plan"):

        st.success(f"Study {topic} for {lab_hours} hours.")

        st.write("Lab Notes:")
        st.write(notes)

elif page == "Graphic Design Planner":

    st.title("Graphic Design Planner")

    tool = st.selectbox(
        "Design Tool",
        ["Photoshop", "Illustrator", "Figma"]
    )

    design_type = st.selectbox(
        "Design Task",
        ["Poster Design", "UI Layout", "Logo Design"]
    )

    design_hours = st.slider("Design Practice Hours", 1, 8)

    if st.button("Generate Design Plan"):

        st.success(f"Work on a **{design_type}** using **{tool}** for {design_hours} hours.")


elif page == "Study Schedule":

    st.title("Study Schedule Generator")

    subjects = st.multiselect(
        "Select Subjects",
        ["Programming", "Networking", "Graphic Design"]
    )

    hours = st.slider("Total Study Hours", 1, 8)

    if st.button("Generate Schedule"):

        data = {
            "Subject": subjects,
            "Study Hours": [hours]*len(subjects)
        }

        df = pd.DataFrame(data)

        st.dataframe(df, use_container_width=True)

        st.success("Study Schedule Generated!")


elif page == "Lab Dashboard":

    st.title("ICS Skill Dashboard")

    chart_data = pd.DataFrame({
        "Skills":[4,3,5],
        "Category":["Programming","Networking","Graphic Design"]
    })

    st.bar_chart(chart_data.set_index("Category"))

    st.metric("Productivity Score", 82)

    with st.expander("Study Tips"):
        st.write("""
        • Code small programs daily  
        • Practice networking using Packet Tracer  
        • Improve design through UI projects
        """)


elif page == "About":

    st.title("About This App")

    st.write("""
**Use Case:**  
This app helps ICS students organize study tasks for Programming, Networking, and Graphic Design.

**Target Users:**  
Information and Computer Science students.

**Inputs:**  
Programming topics, networking labs, and design tasks.

**Outputs:**  
Study plans, schedules, and productivity dashboards.
    """)