import streamlit as st
from backend.pipeline import run_analysis

st.set_page_config(
    page_title="AI Behavior Coach",
    page_icon="🧠",
    layout="centered"
)

st.title("🧠 AI Behavior Coach")


st.markdown("---")

study_hours = st.slider("📚 Study / Work Hours", 0.0, 12.0, 4.0, 0.5)
screen_time = st.slider("📱 Screen Time (hours)", 0.0, 16.0, 6.0, 0.5)
sleep_hours = st.slider("😴 Sleep Hours", 0.0, 10.0, 7.0, 0.5)
mood = st.slider("😊 Mood", 1, 10, 6)

if st.button("🚀 Analyze My Day", type="primary"):
    with st.spinner("Analyzing behavior..."):
        result = run_analysis(
            study_hours=study_hours,
            screen_time=screen_time,
            sleep_hours=sleep_hours,
            mood=mood
        )

    st.markdown("## Result")

    if result["productive"]:
        st.success("✅ Productive Day")
    else:
        st.error("❌ Unproductive Day")

    st.metric("Score", f"{result['score']*100:.0f}/100")
    st.metric("Confidence", f"{result['confidence']*100:.0f}%")
    st.info(f"🧠 AI Advice: {result['intervention']}")
