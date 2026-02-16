import streamlit as st
from orchestrator import run_pipeline
import streamlit as st
import streamlit.components.v1 as components

# ✅ ADD THIS BLOCK RIGHT HERE
components.html("""
<style>
body { margin: 0; }

.bg {
  position: fixed;
  inset: 0;
  z-index: -9999;
  pointer-events: none;
}

.q {
  position: absolute;
  color: #3b82f6;
  opacity: 0.07;
  font-size: 70px;
  font-weight: bold;
  animation: float 12s ease-in-out infinite;
}

@keyframes float {
  0% { transform: translateY(0px); }
  50% { transform: translateY(-30px); }
  100% { transform: translateY(0px); }
}
</style>

<div class="bg">
  <div class="q" style="top:10%; left:15%">?</div>
  <div class="q" style="top:25%; left:70%">?</div>
  <div class="q" style="top:55%; left:30%">?</div>
  <div class="q" style="top:80%; left:80%">?</div>
  <div class="q" style="top:65%; left:55%">?</div>
</div>
""", height=0)

st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Agentic AI Research Assistant")
st.caption("Multi-agent AI workflow powered by local LLMs")
st.divider()

topic = st.text_input(
    "Enter a topic to research",
    placeholder="e.g. Future of autonomous AI agents"
)


if st.button("Run Research"):
    if topic.strip():
        with st.spinner("Running AI workflow..."):
            result = run_pipeline(topic)

        st.subheader("🧠 Research Questions")
        st.markdown(result["questions"])

        st.subheader("🔬 Findings")
        st.markdown(result["findings"])

        st.subheader("📄 Final Report")
        st.markdown(result["report"])

        st.download_button(
            label="Download Report",
            data=result["report"],
            file_name="report.md",
            mime="text/markdown"
        )
