import random 
import streamlit as st 

st.title("Hádací hra")

if "tajne" not in st.session_state:
    st.session_state.tajne = random.randint(1, 100)
    st.session_state.pokusy = 0

tip = st.number_input("Hádej číslo od 1 do 100:", min_value=1, max_value=100, step=1)

if st.button("Hádat"):
    st.session_state.pokusy += 1
    if tip < st.session_state.tajne:
        st.write("Více.")
    elif tip > st.session_state.tajne:
        st.write("Méně.")
    else:
        st.success(f"Gratulujeme! Uhodl jsi tajné číslo {st.session_state.tajne} za {st.session_state.pokusy} pokusů.")
if st.button("Restartovat hru"):
    st.session_state.tajne = random.randint(1, 100)
    st.session_state.pokusy = 0