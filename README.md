# 🦜 LangChain: Chat with SQL DB

A conversational AI app that lets you interact with SQL databases using natural language, powered by LangChain, Groq's LLaMA 3.3 model, and Streamlit.

## Features

- **Natural language querying** — Ask questions about your database in plain English
- **Dual database support** — Connect to a local SQLite database or any MySQL database
- **Streaming responses** — Real-time, token-by-token output via Groq's API
- **Persistent chat history** — Conversation context is maintained within the session
- **Read-only SQLite access** — Local database is opened in read-only mode for safety

## Prerequisites

- Python 3.8+
- A [Groq API key](https://console.groq.com/)
- (Optional) A running MySQL instance

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/arnab06082004/SQL_chatBot
   cd SQL_chatBot
   ```

2. **Install dependencies**

   ```bash
   pip install streamlit langchain langchain-groq sqlalchemy mysql-connector-python
   ```

3. **Add your SQLite database** *(if using local DB)*

   Place your `student.db` SQLite file in the same directory as `app.py`.

## Usage

Run the Streamlit app:

```bash
streamlit run app.py
```

Then open your browser at `http://localhost:8501`.

### Configuration (Sidebar)

| Option | Description |
|---|---|
| **Database** | Choose between the local SQLite `student.db` or a remote MySQL database |
| **MySQL Host** | Hostname or IP of your MySQL server *(MySQL only)* |
| **MySQL User** | Database username *(MySQL only)* |
| **MySQL Password** | Database password *(MySQL only)* |
| **MySQL Database** | Name of the database to connect to *(MySQL only)* |
| **Groq API Key** | Your secret Groq API key |

Once configured, type any question into the chat input and the agent will query the database and respond in natural language.

## Project Structure

```
.
├── app.py          # Main Streamlit application
├── student.db      # Sample SQLite database (required for local mode)
└── README.md
```

## How It Works

1. The app connects to the selected database using SQLAlchemy.
2. A `SQLDatabaseToolkit` gives the LangChain agent tools to inspect and query the database schema.
3. The agent uses the `ZERO_SHOT_REACT_DESCRIPTION` strategy to reason about and answer the user's question.
4. Responses are streamed back to the UI in real time via `StreamlitCallbackHandler`.

## Notes

- The local SQLite database is opened in **read-only mode** (`mode=ro`) to prevent accidental modifications.
- The MySQL connection uses `pool_pre_ping=True` and `pool_recycle=3600` for connection reliability.
- Click **"Clear message history"** in the sidebar to reset the conversation.

## License

MIT
