import streamlit as st
import boto3
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

st.set_page_config(
    page_title="Bedrock Agent Chat",
    page_icon="🤖"
)

st.title("🤖 Asistente Bedrock")

# Leer variables del .env
AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "us-east-1")
AGENT_ID = os.getenv("BEDROCK_AGENT_ID")
AGENT_ALIAS_ID = os.getenv("BEDROCK_AGENT_ALIAS_ID")

if not AGENT_ID or not AGENT_ALIAS_ID:
    st.error("❌ Faltan BEDROCK_AGENT_ID o BEDROCK_AGENT_ALIAS_ID en el .env")
    st.stop()

# Cliente Bedrock Agent Runtime
bedrock_agent = boto3.client(
    "bedrock-agent-runtime",
    region_name=AWS_REGION
)

# Estado de la sesión
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = "streamlit-session"

# Mostrar historial
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input tipo ChatGPT
user_input = st.chat_input("Pregunta sobre el documento...")

def call_agent(prompt: str) -> str:
    response = bedrock_agent.invoke_agent(
        agentId=AGENT_ID,
        agentAliasId=AGENT_ALIAS_ID,
        sessionId=st.session_state.session_id,
        inputText=prompt
    )

    full_response = ""

    # El agente responde en chunks (streaming)
    for event in response["completion"]:
        if "chunk" in event:
            full_response += event["chunk"]["bytes"].decode("utf-8")

    return full_response

# Procesar mensaje
if user_input:
    # Guardar mensaje usuario
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Respuesta del agente
    with st.chat_message("assistant"):
        with st.spinner("Consultando el agente..."):
            answer = call_agent(user_input)
            st.markdown(answer)

    # Guardar respuesta
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
