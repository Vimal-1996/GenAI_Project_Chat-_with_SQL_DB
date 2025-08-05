# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 11:39:56 2025

@author: User
"""

import streamlit as st
import pathlib as Path
from langchain.agents import create_sql_agent
from langchain.sql_database import SQLDatabase
from langchain.agents.agent_types import AgentType
from langchain.callbacks import StreamlitCallbackHandler
from langchain.agents.agent_toolkits import SQLDatabaseToolkit
from sqlalchemy import create_engine
import sqlite3
from langchain_groq import ChatGroq

st.set_page_config(page_title="Langchain: Chat with SQL DB")
st.title(body="Langchain: Chat with SQL db")


st.sidebar.title("Enter Groq API key")
groq_key = st.sidebar.text_input(label="Groq API key", type="password")

st.sidebar.title("Enter Database Details")
localhost = st.sidebar.text_input(label="Enter Localhost", type="default")

user = st.sidebar.text_input(label="Enter MySQL User", type="default")

database = st.sidebar.text_input(label="Enter MySQL Database", type="default")

password = st.sidebar.text_input(label="Enter MySQL Password", type="default")

if st.sidebar.button(label="Update Details"):
    if not (groq_key and localhost and user and database and password):
        st.info("Please Enter All Details")

def configure_api_key():
    return groq_key

#@st.cache_resource(ttl="2h")

llm = ChatGroq(api_key=groq_key, model = "Llama3-8b-8192")


def configureDb(mysqluser=None, mysqlpassword=None, mysqlhost=None, mysqldatabase=None,handle_parsing_errors=True):
    if not (localhost and user and database and password):
        st.error("Please provide all MySQL Connection Details")
        st.stop()
    else:
        return SQLDatabase(create_engine(f"mysql+pymysql://{user}:{password}@{localhost}:{3306}/{database}"))
    

engine =  configureDb(mysqluser=user, 
                      mysqlpassword=password, 
                      mysqlhost=localhost, 
                      mysqldatabase= database)
toolkit= SQLDatabaseToolkit(db=engine, llm=llm)

agent = create_sql_agent(llm, toolkit, verbose=True, agent_type = AgentType.ZERO_SHOT_REACT_DESCRIPTION,max_iterations=10,            # ✅ increase this from default (5)
    max_execution_time=60 )

if "messages" not in st.session_state or st.sidebar.button("Clear message history"):
    st.session_state.messages = [{"role":"Assistant", "content":"how can i help you with"}]


for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

user_query = st.chat_input("Ask anything from database")

if user_query:
    st.session_state.messages.append({"role":"user", "content":user_query})
    st.chat_message("user").write(user_query)

    with st.chat_message("assistant"):
        streamlit_callback = StreamlitCallbackHandler(st.container())
        response = agent.run(user_query,callbacks=[])
        st.session_state.messages.append({"role":"assistant", "content":response})
        st.write(response)
        print(st.session_state.messages)
#print(st.session_state.messages)   



