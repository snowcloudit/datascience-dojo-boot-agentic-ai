"""
MCP Agent - AI agent with Model Context Protocol server integration.
"""

# =============================================================================
# IMPORTS
# =============================================================================

import streamlit as st
import asyncio
import os
import nest_asyncio

from utils.styles import apply_base_css

nest_asyncio.apply()

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI


# =============================================================================
# PAGE SETUP
# =============================================================================

st.set_page_config(
    page_title="MCP Agent",
    page_icon=None,
    layout="centered"
)

st.markdown("""

<style>

    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    #MainMenu, footer { visibility: hidden; }
    /* keep the header (transparent, no Deploy) so the sidebar expand/collapse
       arrow is always reachable */
    [data-testid="stHeader"] { background: transparent !important; box-shadow: none !important; }
    [data-testid="stAppDeployButton"] { display: none !important; }
    .stApp { background-color: #ffffff; }

    /* Force light mode */
    .stApp, .stApp > div, .block-container,
    .stMarkdown, .element-container,
    section[data-testid="stSidebar"],
    section[data-testid="stSidebar"] > div {
        background-color: #ffffff !important;
        color: #111111 !important;
    }
    div[data-testid="stChatInput"],
    div[data-testid="stChatInput"] > div,
    div[data-testid="stChatInput"] textarea {
        background-color: #f9fafb !important;
        color: #111111 !important;
        -webkit-text-fill-color: #111111 !important;
        border-color: #e5e7eb !important;
    }
    .stTextInput input, input, textarea {
        background-color: #f9fafb !important;
        color: #111111 !important;
        -webkit-text-fill-color: #111111 !important;
        border-color: #e5e7eb !important;
    }
    [data-testid="stSidebarContent"] {
        background-color: #ffffff !important;
    }

    /* Force all text visible */
    .stApp * {
        color: #111111 !important;
    }

    /* Alert/warning/success boxes */
    [data-testid="stAlert"],
    [data-testid="stAlert"] * {
        color: #111111 !important;
        -webkit-text-fill-color: #111111 !important;
    }

    /* Module card backgrounds */
    [data-testid="stVerticalBlock"] {
        background-color: #ffffff !important;
    }

    /* Fix password toggle eye button */
    button[data-testid="stTextInputPasswordToggle"],
    button[data-testid="stTextInputPasswordToggle"] svg,
    button[data-testid="stTextInputPasswordToggle"] * {
        background-color: #f9fafb !important;
        color: #111111 !important;
        fill: #111111 !important;
    }

    /* Buttons — MUST come after .stApp * to override it */
    .stButton > button {
        background-color: #f3f4f6 !important;
        color: #111111 !important;
        border: 1px solid #e5e7eb !important;
        border-radius: 6px !important;
        font-size: 0.82rem !important;
        font-weight: 500 !important;
    }
    .stButton > button:hover {
        background-color: #e5e7eb !important;
    }
    .stButton > button * {
        color: #111111 !important;
    }

    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 1rem !important;
        max-width: 860px !important;
    }
    .page-title {
        font-size: 1.4rem;
        font-weight: 600;
        color: #111111;
        margin-bottom: 0.2rem;
        letter-spacing: -0.02em;
    }
    .page-caption {
        font-size: 0.85rem;
        color: #6b7280;
        margin-bottom: 1.25rem;
    }
    .divider {
        border: none;
        border-top: 1px solid #e5e7eb;
        margin: 0 0 1.25rem;
    }
    .info-banner {
        background: #eff6ff;
        border: 1px solid #bfdbfe;
        border-radius: 8px;
        padding: 0.65rem 1rem;
        font-size: 0.82rem;
        color: #1d4ed8 !important;
        margin-bottom: 1.25rem;
    }
    .warn-banner {
        background: #fffbeb;
        border: 1px solid #fcd34d;
        border-radius: 8px;
        padding: 0.65rem 1rem;
        font-size: 0.82rem;
        color: #92400e !important;
        margin-bottom: 1.25rem;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="page-title">MCP Chatbot</div>', unsafe_allow_html=True)
st.markdown('<div class="page-caption">AI agent connected to external tools via the Model Context Protocol.</div>', unsafe_allow_html=True)
st.markdown('<hr class="divider">', unsafe_allow_html=True)


# =============================================================================
# SESSION STATE
# =============================================================================

if "mcp_server_url" not in st.session_state:
    st.session_state.mcp_server_url = ""

if "mcp_api_key" not in st.session_state:
    st.session_state.mcp_api_key = ""

if "mcp_agent" not in st.session_state:
    st.session_state.mcp_agent = None

if "mcp_messages" not in st.session_state:
    st.session_state.mcp_messages = []


# =============================================================================
# CHECK OPENAI KEY FROM HOME PAGE
# =============================================================================

openai_key = st.session_state.get("openai_key", "")

if not openai_key:
    st.markdown("""
    <div class="warn-banner">
        No OpenAI API key found. Please go back to the Home page and save your key first.
    </div>
    """, unsafe_allow_html=True)
    if st.button("Go to Home"):
        st.switch_page("Home.py")
    st.stop()


# =============================================================================
# MCP SERVER CONFIGURATION
# =============================================================================

if not st.session_state.mcp_server_url:
    st.markdown("""
    <div class="info-banner">
        Enter your MCP server URL to connect. Use an API key for servers that
        require Authorization headers (e.g. Zapier MCP).
    </div>
    """, unsafe_allow_html=True)

    st.markdown('[Follow this Zapier MCP guide to get your MCP Server URL and API key](https://academy.datasciencedojo.com/courses/take/final-project-build-a-multi-agent-llm-application/texts/74490959-zapier-mcp-setup-guide)', unsafe_allow_html=True)
    server_url = st.text_input("Server URL", placeholder="https://your-mcp-server.com")
    mcp_api_key = st.text_input("Token", type="password")

    if st.button("Connect to MCP Server"):
        if server_url and (server_url.startswith("http://") or server_url.startswith("https://")):
            st.session_state.mcp_server_url = server_url
            st.session_state.mcp_api_key = mcp_api_key
            st.rerun()
        else:
            st.error("Please enter a valid URL starting with http:// or https://")
    st.stop()
else:
    st.markdown(f"""
    <div class="info-banner">
        OpenAI key loaded · MCP server connected: <strong>{st.session_state.mcp_server_url[:50]}...</strong>
    </div>
    """, unsafe_allow_html=True)


# =============================================================================
# SIDEBAR
# =============================================================================

with st.sidebar:
    st.markdown("**MCP Chatbot**")
    st.caption("Connected to an external MCP tool server.")
    st.divider()
    if st.session_state.mcp_server_url:
        st.caption(f"Server: `{st.session_state.mcp_server_url[:30]}...`")
    if st.button("Clear chat"):
        st.session_state.mcp_messages = []
        st.rerun()
    if st.button("Change MCP Server"):
        st.session_state.mcp_server_url = ""
        st.session_state.mcp_api_key = ""
        st.session_state.mcp_agent = None
        st.session_state.mcp_messages = []
        st.rerun()
    if st.button("Home"):
        st.switch_page("Home.py")


# =============================================================================
# INITIALIZE MCP AGENT
# =============================================================================

if not st.session_state.mcp_agent:
    with st.spinner("Initializing MCP agent..."):
        os.environ["OPENAI_API_KEY"] = openai_key

        async def init_agent():
            server_cfg = {
                "url": st.session_state.mcp_server_url,
                "transport": "streamable_http",
            }
            if st.session_state.mcp_api_key:
                server_cfg["headers"] = {
                    "Authorization": f"Bearer {st.session_state.mcp_api_key}"
                }
            client = MultiServerMCPClient({"server": server_cfg})
            tools = await client.get_tools()
            llm = ChatOpenAI(model="gpt-4o", temperature=0)
            return create_agent(llm, tools=tools)

        try:
            st.session_state.mcp_agent = asyncio.get_event_loop().run_until_complete(init_agent())
        except ExceptionGroup as eg:
            for exc in eg.exceptions:
                st.error(f"MCP sub-error: {type(exc).__name__}: {exc}")
            st.session_state.mcp_server_url = ""
            st.session_state.mcp_agent = None
            st.stop()
        except Exception as e:
            st.error(f"Failed to initialize MCP agent: {type(e).__name__}: {e}")
            st.session_state.mcp_server_url = ""
            st.session_state.mcp_agent = None
            st.stop()


# =============================================================================
# GREETING
# =============================================================================

if not st.session_state.mcp_messages:
    greeting = "Hi! My name is Assistant. I'm connected to an MCP server and ready to use external tools. What can I help you with today?"
    st.session_state.mcp_messages.append({"role": "assistant", "content": greeting})

# =============================================================================
# CHAT HISTORY
# =============================================================================

for message in st.session_state.mcp_messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# =============================================================================
# USER INPUT
# =============================================================================

user_input = st.chat_input("Ask me anything...")

if user_input:
    st.session_state.mcp_messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Processing with MCP tools..."):
            async def run_agent():
                return await st.session_state.mcp_agent.ainvoke({
                    "messages": st.session_state.mcp_messages
                })

            try:
                response = asyncio.get_event_loop().run_until_complete(run_agent())
                response_text = response["messages"][-1].content
                st.write(response_text)
                st.session_state.mcp_messages.append({
                    "role": "assistant",
                    "content": response_text
                })
            except Exception as e:
                error_msg = f"Error: {str(e)}"
                st.error(error_msg)
                st.session_state.mcp_messages.append({
                    "role": "assistant",
                    "content": error_msg
                })