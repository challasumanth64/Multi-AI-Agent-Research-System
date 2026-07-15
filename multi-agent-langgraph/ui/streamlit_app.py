import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import streamlit as st
from app.graph.graph_builder import graph

st.set_page_config(
    page_title="Multi AI Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Multi-Agent AI Assistant")
st.caption("Powered by LangGraph + Mistral AI + Tavily")

st.divider()

question = st.text_area(
    "Enter your question",
    placeholder="Example: Explain LangGraph architecture...",
    height=150,
)

if st.button("🚀 Run Multi-Agent System", use_container_width=True):

    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()

    progress = st.progress(0)
    status = st.empty()

    status.info("🧠 Planner Agent Thinking...")
    progress.progress(20)

    result = graph.invoke(
        {
            "question": question,
            "plan": "",
            "research": "",
            "answer": "",
            "review": "",
        }
    )

    progress.progress(100)
    status.success("✅ All Agents Completed!")

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "📋 Planner",
            "🔍 Research",
            "✍ Writer",
            "✅ Reviewer",
        ]
    )

    with tab1:
        st.markdown(result["plan"])

    with tab2:
        st.markdown(result["research"])

    with tab3:
        st.markdown(result["answer"])

    with tab4:
        st.markdown(result["review"])