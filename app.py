import os
import streamlit as st
from dotenv import load_dotenv
from PIL import Image

from modules.chatbot import (
    get_response,
    ask_pdf,
    analyze_image
)

from modules.pdf_reader import read_pdf
from modules.word_reader import read_docx
from modules.excel_reader import read_excel
from modules.voice import text_to_speech
from modules.database import save_chat
from modules.translator import translate

# -----------------------------
# Load API Key
# -----------------------------
load_dotenv()

st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="wide"
)

# -----------------------------
# Session State
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:

    st.title("🤖 AI Assistant")

    st.markdown("---")

    temperature = st.slider(
        "Temperature",
        0.0,
        1.0,
        0.7
    )

    language = st.selectbox(
        "Translate Response",
        [
            "en",
            "hi",
            "te",
            "fr",
            "es"
        ]
    )

    st.markdown("---")

    pdf = st.file_uploader(
        "📄 Upload PDF",
        type="pdf"
    )

    docx = st.file_uploader(
        "📃 Upload Word",
        type="docx"
    )

    excel = st.file_uploader(
        "📊 Upload Excel",
        type=["xlsx", "xls"]
    )

    image = st.file_uploader(
        "🖼 Upload Image",
        type=["png", "jpg", "jpeg"]
    )

    st.markdown("---")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# -----------------------------
# Main Title
# -----------------------------
st.title("🤖 Gemini AI Assistant")

# -----------------------------
# Display Chat History
# -----------------------------
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# -----------------------------
# Read Uploaded Files
# -----------------------------
pdf_text = ""

if pdf:
    pdf_text = read_pdf(pdf)

doc_text = ""

if docx:
    doc_text = read_docx(docx)

if excel:
    df = read_excel(excel)
    st.subheader("Excel Preview")
    st.dataframe(df)

if image:
    img = Image.open(image)
    st.image(img, width=300)

# -----------------------------
# Chat Input
# -----------------------------
prompt = st.chat_input("Ask anything...")

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                # PDF Chat
                if pdf_text:

                    answer = ask_pdf(
                        pdf_text,
                        prompt
                    )

                # Image Analysis
                elif image:

                    answer = analyze_image(
                        img,
                        prompt
                    )

                # Word File
                elif doc_text:

                    answer = get_response(
                        doc_text + "\n\n" + prompt,
                        temperature
                    )

                # Excel
                elif excel:

                    answer = get_response(
                        df.to_string() + "\n\n" + prompt,
                        temperature
                    )

                # Normal Chat
                else:

                    answer = get_response(
                        prompt,
                        temperature
                    )

                st.markdown(answer)

                # Voice Output
                audio = text_to_speech(answer)
                st.audio(audio)

                # Translate
                translated = translate(
                    answer,
                    language
                )

                st.markdown("### 🌍 Translated")
                st.write(translated)

                # Save Database
                save_chat(
                    prompt,
                    answer
                )

                # Download Button
                st.download_button(
                    "📥 Download Chat",
                    answer,
                    file_name="chat.txt"
                )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except Exception as e:

                st.error(e)