import streamlit as st

from workflow import run_workflow

from pdf_utils import create_pdf


# Page Config

st.set_page_config(
    page_title="AI Agile Requirement Generator",
    page_icon="🚀",
    layout="wide"
)


# Title

st.title(
    "🚀 AI Agile Requirement Generator"
)

st.write(
    """
    Convert software requirements into:

    ✅ Requirement Analysis

    ✅ Epic

    ✅ User Stories

    ✅ Acceptance Criteria

    ✅ Tasks

    using LangGraph + Mistral
    """
)

# Workflow Architecture

st.info(
    """
Workflow:

Requirement
➡ Analysis
➡ Epic
➡ User Stories
➡ Acceptance Criteria
➡ Tasks
"""
)

# Requirement Input

requirement = st.text_area(

    "Enter Requirement",

    height=250,

    placeholder="""
Build a Login System with Google Authentication.

Users should be able to:

- Login using email/password
- Login using Google
- Logout securely
- Reset password
"""
)


# Generate Button

if st.button("Generate Agile Artifacts"):

    if not requirement.strip():

        st.warning(
            "Please enter a requirement."
        )

    else:

        with st.spinner(
            "Generating Agile Artifacts..."
        ):

            result = run_workflow(
                requirement
            )

        st.success(
            "Artifacts Generated Successfully!"
        )

        # Analysis
        with st.expander(
            "📊 Requirement Analysis",
            expanded=True
        ):
            st.markdown(result["analysis"])

        # Epic
        with st.expander("🎯 Epic"):
            st.markdown(result["epic"])

        # User Stories
        with st.expander("📖 User Stories"):
            st.markdown(result["user_stories"])

        # Acceptance Criteria
        with st.expander("✅ Acceptance Criteria"):
            st.markdown(result["acceptance_criteria"])

        # Tasks
        with st.expander("🛠 Tasks"):
            st.markdown(result["tasks"])

        # ------------------
        # PDF Download
        # ------------------

        full_output = f"""

REQUIREMENT ANALYSIS

{result["analysis"]}


EPIC

{result["epic"]}


USER STORIES

{result["user_stories"]}


ACCEPTANCE CRITERIA

{result["acceptance_criteria"]}


TASKS

{result["tasks"]}

"""

        pdf_file = create_pdf(
            full_output
        )

        st.download_button(
            label="📥 Download Agile Artifacts PDF",
            data=pdf_file,
            file_name="Agile_Artifacts.pdf",
            mime="application/pdf"
        )