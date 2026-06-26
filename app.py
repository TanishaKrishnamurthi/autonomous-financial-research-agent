import streamlit as st
from graph.graph_builder import graph

st.title(
    "Autonomous Financial Research Agent"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

query = st.text_input(
    "Enter company name"
)

if st.button(
    "Generate Answer"
):

    initial_state = {
        "query": query,
        "retry_count": 0
    }

    result = graph.invoke(
        initial_state
    )

    st.session_state.messages.append(
        {
            "query": query,
            "report": result["report"]
        }
    )

st.sidebar.title("Previous Chats")

for i, message in enumerate(st.session_state.messages):

    if st.sidebar.button(message["query"], key=i):

        st.session_state.current_report = message["report"]

if "current_report" in st.session_state:

    st.markdown(
        st.session_state.current_report
    )


if "current_report" in st.session_state:

    st.markdown(
        st.session_state.current_report
    )