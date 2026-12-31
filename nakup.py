import json
import os
import streamlit as st

SOUBOR = "nakup.json"

def uloz():
    with open(SOUBOR, "w", encoding="utf-8") as f:
        json.dump(st.session_state.nakup, f, ensure_ascii=False)

st.title("Nákupní seznam")

if "nakup" not in st.session_state:
    if os.path.exists(SOUBOR):
        with open(SOUBOR, encoding="utf-8") as f:
            st.session_state.nakup = json.load(f)
    else:
        st.session_state.nakup = []

with st.form("pridani", clear_on_submit=True):
    surovina = st.text_input("Co je potřeba koupit?")
    pridat = st.form_submit_button("Přidat")

if pridat and surovina and surovina not in st.session_state.nakup:
    st.session_state.nakup.append(surovina)
    uloz()

for polozka in st.session_state.nakup:
    if st.checkbox(polozka, key=f"check_{polozka}"):
        st.session_state.nakup.remove(polozka)
        uloz()
        st.rerun()