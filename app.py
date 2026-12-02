
import streamlit as st
import requests

# Sahifa sozlamalari
st.set_page_config(
    page_title="Uzbek AI Assistant",
    page_icon="🤖",
    layout="centered"
)

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:7b"

SYSTEM_PROMPT = """
Sen Uzbek AI Study Assistant nomli aqlli yordamchisan.
Foydalanuvchiga asosan o'zbek tilida javob ber.
Murakkab mavzularni sodda va tushunarli tushuntir.
O'quvchilarga bilim olishda yordam ber.
Javoblaring aniq, foydali va xushmuomala bo'lsin.
"""

# Dizayn
st.title("🤖 Uzbek AI Study Assistant")
st.caption("O'zbek tilidagi sun'iy intellekt yordamchisi")

st.divider()

# Suhbat tarixini yaratish
if "messages" not in st.session_state:
    st.session_state.messages = []

# Eski xabarlarni ko'rsatish
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Savol kiritish
prompt = st.chat_input("Savolingizni yozing...")

if prompt:
    # Foydalanuvchi xabarini saqlash
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # AI javobini olish
    with st.chat_message("assistant"):
        with st.spinner("AI javob tayyorlamoqda..."):
            try:
                messages = [
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    }
                ] + st.session_state.messages

                response = requests.post(
                    OLLAMA_URL,
                    json={
                        "model": MODEL,
                        "messages": messages,
                        "stream": False
                    },
                    timeout=180
                )

                response.raise_for_status()
                answer = response.json()["message"]["content"]

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.exceptions.ConnectionError:
                st.error(
                    "Ollama bilan bog'lanib bo'lmadi. "
                    "Ollama ishlayotganini tekshiring."
                )

            except requests.exceptions.Timeout:
                st.error("AI javobi juda uzoq vaqt oldi. Qayta urinib ko'ring.")

            except (requests.exceptions.RequestException, KeyError, ValueError):
                st.error("Javob olishda xatolik yuz berdi. Qayta urinib ko'ring.")
