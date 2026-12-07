import streamlit as st
from backend import ai_response

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""<div style="
        border: 5px solid #9B5CFF;
        border-radius: 50px;
        padding: 15px;
        text-align: center;
        margin-bottom: 50px;
        background: linear-gradient(#272169, #4B0082, #151322);
    "><h1 style="
    font-family: 'Playfair Display', serif;
    font-size: 42px;
    background: linear-gradient(#00E5FF, #7971EB, #FF4ECD);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent">Welcome to chat AI</h1>
    </div>
""", unsafe_allow_html=True)


st.write("👾How can i help?")

if "messages" not in st.session_state:
    st.session_state.messages =[]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

st.markdown("""
<style>
.stChatInput button {
    background-color: #9B5CFF;
}
</style>
""", unsafe_allow_html=True)

question = st.chat_input("What would you like to ask?")

st.markdown("""<style>
                [data-testid="stChatMessageAvatarUser"] {
                background-color: #BC5EC4;
                color: white;
                }
                [data-testid="stChatMessageAvatarAssistant"] {
                background-color: #9B5CFF;
                color: white;
                }
                </style>""", unsafe_allow_html=True)

if question:
    question = question.strip()

    if not question:

        st.warning("Please enter a question.")

    else:
        with st.chat_message("user"):
            st.write(question)

        st.session_state.messages.append({
             "role":"user",
            "content": question
        })
        try:
            with st.chat_message("assistant"):
                

                with st.spinner("Thinking...."):
                    response = ai_response(question)

                st.write(response)

            st.session_state.messages.append({
                "role":"assistant",
                "content": response
            })
            

        except Exception as error:

            st.error(
                "unable to get response. "
                "please check your API and internet connection"
            )
            st.caption(f"error: {error}")