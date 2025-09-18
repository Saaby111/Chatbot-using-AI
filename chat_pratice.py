import streamlit as st

st.title("Chat Window")

with st.chat_message("assistant"):
    st.markdown("Hi, am ai Assistant")

with st.chat_message("human"):
    st.markdown("Am planning a vacation in Dubai")