
import streamlit as st
from questions import organisatorisches, mediensystem, camerini

st.set_page_config(page_title="Lern-App Gesundheitskommunikation", layout="centered")

st.title("📘 Interaktive Lern-App")
st.write("Wähle ein Skript und beantworte die Fragen. GPT gibt dir Rückmeldung zu deiner Antwort.")

topic_map = {
    "Organisatorisches (GP.105)": organisatorisches.questions,
    "Mediensystem Schweiz": mediensystem.questions,
    "Theorien der Gesundheitskommunikation (Camerini)": camerini.questions
}

selected_topic = st.selectbox("Wähle ein Skript:", list(topic_map.keys()))
questions = topic_map[selected_topic]

score = 0
for i, q in enumerate(questions):
    st.subheader(f"Frage {i+1}: {q['question']}")
    selected = st.radio("Antwort:", q["options"], key=f"q{i}")
    if st.button(f"Antwort prüfen {i+1}", key=f"check{i}"):
        correct = q["options"][q["answer"]]
        if selected == correct:
            st.success("✅ Richtig!")
            score += 1
        else:
            st.error(f"❌ Falsch. Richtige Antwort: {correct}")
        st.info(f"🧠 GPT-Kommentar: {q['comment']}")

st.markdown("---")
st.write(f"**Dein aktueller Punktestand: {score} von {len(questions)}**")
