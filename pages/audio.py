# # import streamlit as st
# # from urllib.parse import quote
# # from IPython.display import Audio
# # HF_BASE = "https://huggingface.co/datasets/TaigiSpeech/TaigiSpeech/resolve/main/data"

# # file_name = st.query_params.get("file_name", "")

# # if not file_name:
# #     st.stop()

# # file_name = file_name.replace("\\", "/").lstrip("/")

# # hf_url = f"{HF_BASE}/{quote(file_name, safe='/')}"

# # st.write(f"Playing audio from: {hf_url}")
# # st.audio(hf_url)

import streamlit as st
import requests
import base64

HF_BASE = (
    "https://huggingface.co/datasets/"
    "TaigiSpeech/TaigiSpeech/resolve/main/data"
)

file_name = st.query_params.get("file_name", "")
# st.write(f"Requested file: {file_name}")

if not file_name:
    st.stop()

hf_url = f"{HF_BASE}/{file_name}"

audio_bytes = requests.get(hf_url).content

b64 = base64.b64encode(audio_bytes).decode("ascii")

st.text(
    f"data:audio/wav;base64,{b64}"
)

# st.audio(f"{hf_url}")
# st.audio(f"data:audio/wav;base64,{b64}")