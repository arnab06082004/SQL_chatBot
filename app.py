import streamlit as st
from pathlib import Path

from langchain.agents import create_sql_agent
from langchain.sql_database import SQLDatabase
from langchain.agents.agent_types import AgentType
from langchain.callbacks import StreamlitCallbackHandler
from langchain.agents.agent_toolkits import SQLDatabaseToolkit

from sqlalchemy import create_engine
import sqlite3

from langchain_groq import ChatGroq


st.set_page_config(page_title="LangChain: Chat with SQL DB", page_icon="🦜")
st.title("🦜 LangChain: Chat with SQL DB")

LOCALDB = 'USE_LOCALDB'
MYSQL = 'USE_MYSQL'

radio_opt = ['Use SQLite 3 database Student.db','Connect to your SQL Database']
radio = st.sidebar.radio(label='Choose the DB you want to chat', options=radio_opt) 

if radio_opt.index(radio) == 1:
    db_uri = MYSQL
    mysql_host = st.sidebar.text_input('MySQL Host')
    mysql_user = st.sidebar.text_input('MySQL User')
    mysql_password = st.sidebar.text_input('MySQL Password',type='password')
    mysql_db = st.sidebar.text_input('MySQL Database')
else :
    db_uri = LOCALDB

api_key = st.sidebar.text_input(label='Groq API Key',type='password')

if not db_uri:
    st.info('Please enter database information and URI')
if not api_key:
    st.info('Please enter Groq API Key')
    st.stop()

llm =ChatGroq(model='llama-3.3-70b-versatile',streaming=True,api_key=api_key)

@st.cache_resource(ttl="2h")
def configure_db(
    db_uri,
    mysql_host=None,
    mysql_user=None,
    mysql_password=None,
    mysql_db=None
):
    if db_uri == LOCALDB:
        dbfilepath = (Path(__file__).parent / "student.db").absolute()
        print(dbfilepath)

        creator = lambda: sqlite3.connect(
            f"file:{dbfilepath}?mode=ro",
            uri=True
        )

        return SQLDatabase(create_engine("sqlite:///", creator=creator))

    elif db_uri == MYSQL:
        if not (mysql_host and mysql_user and mysql_password and mysql_db):
            st.error("Please provide all MySQL connection details.")
            st.stop()

        return SQLDatabase(
            create_engine(
                f"mysql+mysqlconnector://{mysql_user}:{mysql_password}@{mysql_host}/{mysql_db}",
                pool_pre_ping=True,
                pool_recycle=3600
            )
        )

if db_uri == MYSQL:
    db = configure_db(db_uri,mysql_host,mysql_user,mysql_password,mysql_db)
else:
    db = configure_db(db_uri)

toolkit = SQLDatabaseToolkit(llm=llm,db=db)

agent = create_sql_agent(llm=llm,toolkit=toolkit,agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,handle_parsing_errors=True,
    verbose=True)

if 'message' not in st.session_state or st.sidebar.button('Clear message history'):
    st.session_state['message'] = [{'role': 'assistant','content': 'How can I help you?'}]

for msg in st.session_state.message:
    st.chat_message(msg['role']).write(msg['content'])

query = st.chat_input(placeholder='ask anything from the database')

if query:
    st.session_state.message.append({'role':'user','content':query})
    st.chat_message('user').write(query)

    with st.chat_message('assistant'):
        streamlit_callback = StreamlitCallbackHandler(st.container())
        response = agent.run(query,callbacks=[streamlit_callback])
        st.session_state.message.append({'role':'assistant','content':response})
        st.write(response)




