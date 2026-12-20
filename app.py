import random
from pathlib import Path

import cv2
import joblib
import numpy as np
import streamlit as st

from features import create_hands, extract_from_bgr

st.set_page_config(page_title="İşaretle", page_icon="🤟")
st.title("🤟 İşaretle – İşaret Dili Alfabesi Öğren")

if not Path("model.pkl").exists():
    st.error("model.pkl bulunamadı. Önce `python train.py` komutunu çalıştır.")
    st.stop()


@st.cache_resource
def load():
    return joblib.load("model.pkl"), create_hands()


model, hands = load()
letters = list(model.classes_)

if "target" not in st.session_state:
    st.session_state.target = random.choice(letters)
    st.session_state.score = 0
    st.session_state.round = 0
    st.session_state.done = False

st.subheader(f"Bu harfi göster: **{st.session_state.target}**")
st.write(f"Puan: {st.session_state.score}")

source = st.radio("Giriş", ["Kamera", "Fotoğraf yükle"], horizontal=True)
key = f"input_{st.session_state.round}"
if source == "Kamera":
    data = st.camera_input("Elini göster", key=key)
else:
    data = st.file_uploader("Fotoğraf seç", type=["jpg", "jpeg", "png"], key=key)

if data is not None:
    img = cv2.imdecode(np.frombuffer(data.getvalue(), np.uint8), cv2.IMREAD_COLOR)
    vec = extract_from_bgr(img, hands)
    if vec is None:
        st.warning("El bulunamadı, tekrar dene.")
    else:
        pred = model.predict([vec])[0]
        if pred == st.session_state.target:
            st.success(f"Doğru! ✅ ({pred})")
            if not st.session_state.done:
                st.session_state.score += 1
                st.session_state.done = True
        else:
            st.error(f"Tekrar dene. Model '{pred}' gördü.")

if st.button("Yeni harf"):
    st.session_state.target = random.choice(letters)
    st.session_state.round += 1
    st.session_state.done = False
    st.rerun()
