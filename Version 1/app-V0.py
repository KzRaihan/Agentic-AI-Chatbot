# ==========================================
### Import necessary Libraries
# ==========================================
from agentic_chatbot_backend_V2 import chatbot
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
import streamlit as st


# ==========================================
# Define a Title and thread of the app
# ==========================================
st.title("Agentic Chatbot with LangGraph")


# configurable
thread_id = "1"
CONFIG = {
    "configurable":{"thread_id": thread_id}
}

# ================================================================
# Create an list of conversational history that store into session state
# ================================================================
if 'message_history' not in st.session_state:
    st.session_state['message_history']=[]

# loading the conversation history
for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input = st.chat_input("Type here")

if user_input:
    # First add the user message to message history
    st.session_state['message_history'].append({
        'role': 'user', 
        'content': user_input
        })

    with st.chat_message('user'):
        st.text(user_input)

    response = chatbot.invoke({
        'messages': [HumanMessage(content=user_input)]
    }, config=CONFIG)

    ai_message = response['messages'][-1].content
    
    # 2nd add the AI message to message_history
    st.session_state['message_history'].append({
        'role': 'assistant',
        'content': 'ai_message'
    })
    with st.chat_message('assistant'):
        st.text(ai_message)
# for run this 
# use-> streamlit run app.py