import random 
import streamlit as st 

st.title("Hádací hra")

if "tajne" not in st.session_state:
    st.session_state.tajne = random.randint(1, 100)
    st.session_state.pokusy = 0
    st.session_state.zprava = ""
    st.session_state.tipy = []

tip = st.number_input("Hádej číslo od 1 do 100:", min_value=1, max_value=100, step=1)

if st.button("Hádat", disabled=st.session_state.pokusy >=7):
    st.session_state.pokusy += 1
    st.session_state.tipy.append(tip)
    if tip < st.session_state.tajne:
        st.session_state.zprava = "více."
    elif tip > st.session_state.tajne:
        st.session_state.zprava = "méně."
    else:
        st.session_state.zprava = f"Gratulujeme! Uhodl jsi tajné číslo {st.session_state.tajne} za {st.session_state.pokusy} pokusů."
    st.rerun()

st.write(st.session_state.zprava)
st.write(f"Tvoje tipy: {st.session_state.tipy}")
st.write(f"Zbývá ti {7 - st.session_state.pokusy} pokusů.")

if st.button("Restartovat hru"):
    st.session_state.tajne = random.randint(1, 100)
    st.session_state.pokusy = 0
    st.session_state.zprava = ""
    st.rerun()