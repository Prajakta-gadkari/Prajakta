{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "392ec433-471b-4af4-a0d3-1333f98114f3",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Success\n"
     ]
    }
   ],
   "source": [
    "import google.generativeai\n",
    "print(\"Success\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "8c926179-96f5-447f-9ece-237f86a99c85",
   "metadata": {},
   "outputs": [
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "2026-02-26 18:33:57.121 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.123 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.126 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.127 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.128 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.131 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.132 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.134 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.135 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.136 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.138 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.139 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.141 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.142 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.143 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.144 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.145 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.146 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.147 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.148 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.149 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.150 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.151 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.152 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n",
      "2026-02-26 18:33:57.153 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.\n"
     ]
    }
   ],
   "source": [
    "import streamlit as st\n",
    "import google.generativeai as genai\n",
    "\n",
    "# ==========================================\n",
    "# 1. THE SETUP (Backend Configuration)\n",
    "# ==========================================\n",
    "\n",
    "# Page configuration (Browser tab title and icon)\n",
    "st.set_page_config(page_title=\"Gemini Chatbot\", page_icon=\"🤖\")\n",
    "\n",
    "st.title(\"🤖 My Gemini Chatbot\")\n",
    "st.caption(\"A wrapper combining Frontend, Backend, and the Gemini Brain.\")\n",
    "\n",
    "# Sidebar for API Key (Keeps your key secure)\n",
    "api_key = st.sidebar.text_input(\"Enter your Gemini API Key\", type=\"password\")\n",
    "st.sidebar.markdown(\"[Get your free API key here](https://aistudio.google.com/app/apikey)\")\n",
    "\n",
    "# Initialize Chat History in Session State (This acts as the backend memory)\n",
    "if \"messages\" not in st.session_state:\n",
    "    st.session_state.messages = []\n",
    "\n",
    "# ==========================================\n",
    "# 2. THE BRAIN (Gemini Integration)\n",
    "# ==========================================\n",
    "def get_gemini_response(prompt, api_key, history):\n",
    "    \"\"\"\n",
    "    Connects to Google's Gemini API to generate a response.\n",
    "    \"\"\"\n",
    "    genai.configure(api_key=api_key)\n",
    "    # Using 'gemini-1.5-flash' as it is fast and free-tier friendly\n",
    "    model = genai.GenerativeModel(\"gemini-1.5-flash\")\n",
    "    \n",
    "    # Prepare history for Gemini (Needs specific format: role='user'/'model')\n",
    "    gemini_history = []\n",
    "    for msg in history:\n",
    "        role = \"user\" if msg[\"role\"] == \"user\" else \"model\"\n",
    "        gemini_history.append({\"role\": role, \"parts\": [msg[\"content\"]]})\n",
    "    \n",
    "    # Start a chat session with history\n",
    "    chat = model.start_chat(history=gemini_history)\n",
    "    \n",
    "    try:\n",
    "        response = chat.send_message(prompt)\n",
    "        return response.text\n",
    "    except Exception as e:\n",
    "        return f\"Error connecting to Brain: {str(e)}\"\n",
    "\n",
    "# ==========================================\n",
    "# 3. THE FRONTEND (User Interface)\n",
    "# ==========================================\n",
    "\n",
    "# Display previous messages (Re-renders the chat history)\n",
    "for message in st.session_state.messages:\n",
    "    with st.chat_message(message[\"role\"]):\n",
    "        st.markdown(message[\"content\"])\n",
    "\n",
    "# Chat Input Widget\n",
    "if prompt := st.chat_input(\"What is on your mind?\"):\n",
    "    \n",
    "    if not api_key:\n",
    "        st.error(\"Please enter your API Key in the sidebar to activate the Brain.\")\n",
    "        st.stop()\n",
    "\n",
    "    # 1. Display User Message\n",
    "    with st.chat_message(\"user\"):\n",
    "        st.markdown(prompt)\n",
    "    \n",
    "    # 2. Add User Message to History (Backend)\n",
    "    st.session_state.messages.append({\"role\": \"user\", \"content\": prompt})\n",
    "\n",
    "    # 3. Get Response from Brain\n",
    "    with st.chat_message(\"assistant\"):\n",
    "        message_placeholder = st.empty()\n",
    "        with st.spinner(\"Thinking...\"):\n",
    "            # Call the Brain function\n",
    "            full_response = get_gemini_response(\n",
    "                prompt, \n",
    "                api_key, \n",
    "                st.session_state.messages[:-1] # Pass history excluding current prompt\n",
    "            )\n",
    "            message_placeholder.markdown(full_response)\n",
    "    \n",
    "    # 4. Add AI Response to History (Backend)\n",
    "    st.session_state.messages.append({\"role\": \"assistant\", \"content\": full_response})"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "id": "dca56009-1ff4-498c-9208-e67a48a4711a",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
