import streamlit as st

st.set_page_config(page_title="Adaptive Learning Assistant")

st.title("Adaptive Learning Assistant")
st.write("This application adapts its content based on the user's experience level.")

experience = st.selectbox(
    "Select your experience level:",
    ["Beginner", "Intermediate", "Advanced"]
)

topic = st.selectbox(
    "Choose a topic:",
    ["Artificial Intelligence", "Machine Learning", "Human-Computer Interaction"]
)

st.write("---")
st.subheader("Learning Content")
if topic == "Artificial Intelligence":

    if experience == "Beginner":
        st.info("""
        Artificial Intelligence (AI) is the ability of computers to perform tasks
        that normally require human intelligence, such as learning, reasoning,
        and decision making.
        """)

    elif experience == "Intermediate":
        st.info("""
        Artificial Intelligence (AI) combines algorithms, data, and computing
        power to automate decision-making and pattern recognition tasks.
        Examples include recommendation systems and virtual assistants.
        """)

    else:
        st.info("""
        Artificial Intelligence encompasses machine learning, deep learning,
        natural language processing, computer vision, and autonomous decision
        systems that simulate cognitive functions.
        """)

elif topic == "Machine Learning":

    if experience == "Beginner":
        st.info("""
        Machine Learning is a type of AI that allows computers to learn from
        data without being explicitly programmed.
        """)

    elif experience == "Intermediate":
        st.info("""
        Machine Learning uses training data to create predictive models.
        Common techniques include classification and regression.
        """)

    else:
        st.info("""
        Machine Learning involves supervised, unsupervised, and reinforcement
        learning approaches using optimization and statistical modeling.
        """)

elif topic == "Human-Computer Interaction":

    if experience == "Beginner":
        st.info("""
        Human-Computer Interaction (HCI) focuses on how people use and interact
        with computers and software systems.
        """)

    elif experience == "Intermediate":
        st.info("""
        HCI studies usability, accessibility, user experience, and interface
        design to improve interactions between users and technology.
        """)

    else:
        st.info("""
        HCI incorporates cognitive psychology, interaction design, usability
        engineering, accessibility standards, and adaptive interface research.
        """)
st.write("---")
st.subheader("Recommended Next Topics")

if experience == "Beginner":
    st.success("""
    Recommended:
    - What is AI?
    - Basic Machine Learning Concepts
    - Introduction to HCI
    """)

elif experience == "Intermediate":
    st.success("""
    Recommended:
    - Neural Networks
    - Data Visualization
    - User Experience Design
    """)

else:
    st.success("""
    Recommended:
    - Deep Learning Architectures
    - Reinforcement Learning
    - Intelligent User Interfaces
    """)
st.write("---")
dark_mode = st.checkbox("Enable Dark Mode Preference")

if dark_mode:
    st.info("Dark mode preference saved for this session.")
else:
    st.info("Light mode preference selected.")