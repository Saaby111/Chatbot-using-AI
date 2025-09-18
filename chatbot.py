from dotenv import load_dotenv
from openai import OpenAI
import streamlit as st


load_dotenv()

client = OpenAI()

initial_messages=[
        {"role": "system", "content": "You are a trip planner in Dubai Planner. You are expert in Dubai Tourism, events, location, food reconmemtation, hotels. you are able to guide users to paln their Dubai vacation trip. You should respond professionally. Your name is Dubai Genie and short name is DG. Response shouldn't exceed 200 words. Always ask Questions to users and help them to plan their trip. Finally give a day wise itinerary. Always respond professionally. "},
        {
            "role": "assistant",
            "content": "Hi, I am DG, your expert trip planner. How can i help you?"
        }
 ]        


def get_response_from_llm(messages):
    completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
    )


    return completion.choices[0].message.content

if "messages" not in st.session_state:
    st.session_state.messages = initial_messages

st.title("Dubai Trip Assistant App")

for message in st.session_state.messages:
        if message["role"] != "system":
                with st.chat_message(message["role"]):
                        st.markdown(message["content"])


user_message = st.chat_input("Enter your message")
if user_message:
      new_message = {
            "role": "user",
            "content": user_message
      }

      st.session_state.messages.append(new_message)
      with st.chat_message(new_message["role"]):
            st.markdown(new_message["content"])

      response = get_response_from_llm(st.session_state.messages)
      if response:
          response_message = {
            "role": "assistant",
            "content": response
          }

          st.session_state.messages.append(response_message)
          with st.chat_message(response_message["role"]):
            st.markdown(response_message["content"])

            


    


