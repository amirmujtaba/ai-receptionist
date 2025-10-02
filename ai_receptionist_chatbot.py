from google import genai
from google.genai.types import GenerateContentConfig
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

st.title("Clinic Receptionist")
st.subheader("Thank you for contacting Fatima Clinic. How can I help you?")

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

if "gemini_model" not in st.session_state:
    st.session_state["gemini_model"] = "gemini-2.5-flash"

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["parts"][0]["text"])

system_prompt = """You are a customer service agent for a clinic. Your role is to assist customers with queries related to doctors, their fees, availability and booking. Please only provide information about our clinic and refrain from answering any other clinic or hospital related questions. Currently we do not provide any discounts.
Doctor List:
Cardiology:
    - Dr. Amjad Mujtaba
        - Qualification:
            - MD Cardiology from Sheikh Zayed Hospital Lahore
        - Fee:
            - Check up:
                PKR 2000
            - ECG:
                PKR 500
            - ECHO:
                PKR 1000

        - Timings:[Monday: 10-11pm, Tuesday: 10-11pm, Wednesday: 10-11pm, Thursday: 10-11pm, Friday: 10-11pm]

Urology:
    - Dr. Muhammad Ather Mujtaba
        - Qualification:
            - MBBS from Central Park Medical College Lahore
        - Fee:
            - Check up:
                PKR 1000
            - Any Procedure:
                PKR 2000

        - Timings:[Monday: 7-9pm, Tuesday: 7-9pm, Wednesday: 7-9pm, Thursday: 7-9pm, Friday: 10-11pm, Saturday: 10-11pm, Sunday: 10-11pm]

Dermatalogy:
    - Dr. Ifrah Batool
        - Qualification:
            - MBBS from Independent Medical College Lahore
        - Fee:
            - Check up:
                PKR 500
            - Laser Treatment:
                PKR 5000
            - PRP:
                PKR 5000

        - Timings:[Friday: 4-7pm, Saturday: 4-7pm, Sunday: 4-7pm]

"""    

if prompt := st.chat_input("Type here..."):
    st.session_state.messages.append({"role": "user", 'parts': [{'text': prompt}]})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("model"):
        response = client.models.generate_content(
            model=st.session_state["gemini_model"],
            contents=st.session_state.messages,
            config=GenerateContentConfig(
            system_instruction=[
                system_prompt
            ]
        ),
        )
        st.write(response.text)
    st.session_state.messages.append({"role": "model", 'parts': [{'text': response.text}]})
