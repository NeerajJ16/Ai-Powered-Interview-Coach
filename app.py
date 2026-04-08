import streamlit as st
import time

from chains.interviewer import create_interview_with_history
from chains.evaluator import create_evaluation_chain, create_report_generator

# =========================
# CONFIG
# =========================
MAX_QUESTIONS = 4
SESSION_ID = "streamlit_session"

config = {
        "interview_type": "technical data analysis",
        "level": "mid",
        "focus_area": "Data Analysis and Reporting using SQL"
    }

# =========================
# INIT CHAINS
# =========================
interviewer = create_interview_with_history()
evaluator, parser = create_evaluation_chain()

report_generator, report_parser = create_report_generator()

# =========================
# SESSION STATE INIT
# =========================
if "messages" not in st.session_state:
    st.session_state.messages = []

if "question_count" not in st.session_state:
    st.session_state.question_count = 1

if "current_question" not in st.session_state:
    st.session_state.current_question = None

if "scores" not in st.session_state:
    st.session_state.scores = []

if "transcript" not in st.session_state:
    st.session_state.transcript = []

if "finished" not in st.session_state:
    st.session_state.finished = False

# =========================
# UI HEADER
# =========================
st.title("🎤 AI Interview Coach")

# =========================
# TYPEWRITER EFFECT
# =========================
def typewriter(text, placeholder, speed=0.01):
    output = ""
    for char in text:
        output += char
        placeholder.markdown(output)
        time.sleep(speed)

# =========================
# START INTERVIEW
# =========================
if not st.session_state.messages:
    first_q = interviewer.invoke(
        {
            **config,
            "input": "Start the interview with the first question."
        },
        config={"configurable": {"session_id": SESSION_ID}}
    )

    st.session_state.current_question = first_q
    st.session_state.messages.append(("interviewer", first_q))

# =========================
# DISPLAY CHAT HISTORY
# =========================
for role, msg in st.session_state.messages:
    with st.chat_message(role):
        st.markdown(msg)

# =========================
# FINAL REPORT
# =========================
if st.session_state.finished:
    st.success("Interview Complete!")

    final_report = report_generator.invoke({
    "position": config["focus_area"],
    "level": config["level"],
    "interview_type": config["interview_type"],
    "transcript": "\n".join(st.session_state.transcript),
    "scores": st.session_state.scores,
    "format_instructions": report_parser.get_format_instructions()
})

    st.subheader("📊 Final Report")
    st.write(f"**Overall Score:** {final_report.overall_score}/10")
    st.write(f"**Recommendation:** {final_report.recommendation}")
    st.write(f"**Summary:** {final_report.summary}")

    st.subheader("💪 Strengths")
    for s in final_report.strengths:
        st.write(f"- {s}")

    st.subheader("📉 Areas to Improve")
    for a in final_report.areas_to_improve:
        st.write(f"- {a}")

    st.subheader("📚 Suggested Topics")
    for t in final_report.suggested_topics_to_study:
        st.write(f"- {t}")

    st.stop()

# =========================
# USER INPUT
# =========================
user_input = st.chat_input("Type your answer...")

if user_input:
    # 1️⃣ Show user message instantly
    st.session_state.messages.append(("user", user_input))

    with st.chat_message("user"):
        st.markdown(user_input)

    # 2️⃣ Show interviewer thinking
    with st.chat_message("interviewer"):
        placeholder = st.empty()
        placeholder.markdown("💭 *Thinking...*")

        # ⚠️ Only ask next question if not finished
        if st.session_state.question_count < MAX_QUESTIONS:
            next_q = interviewer.invoke(
                {
                    **config,
                    "input": user_input
                },
                config={"configurable": {"session_id": SESSION_ID}}
            )

            typewriter(next_q, placeholder)

        else:
            next_q = None
            placeholder.markdown("✅ *Wrapping up interview...*")

    # 3️⃣ Run evaluation silently (non-blocking UX)
    feedback = evaluator.invoke({
        "question": st.session_state.current_question,
        "level": config["level"],
        "answer": user_input,
        "format_instructions": parser.get_format_instructions()
    })

    # Store evaluation
    st.session_state.scores.append(feedback.score)

    st.session_state.transcript.append(
        f"Q: {st.session_state.current_question}\nA: {user_input}"
    )

    # 4️⃣ Increment AFTER answer (correct logic)
    st.session_state.question_count += 1

    # 5️⃣ Update next question ONLY if exists
    if next_q:
        st.session_state.current_question = next_q
        st.session_state.messages.append(("interviewer", next_q))

    # 6️⃣ End condition AFTER last answer
    if st.session_state.question_count > MAX_QUESTIONS:
        st.session_state.finished = True

    st.rerun()