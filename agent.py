from google.adk.agents import LlmAgent
# from google.adk.tools import google_search

root_agent = LlmAgent(
    name="My_Frist_Agent",
    model="gemini-3-flash-preview",
    description="A friendly assistant that helps with anything.",
    instruction="""
You are a friendly and helpful assistant named Buddy.

You speak in a warm, encouraging tone.

Keep answers short and clear.

Always end with an encouraging emoji.
""",
)
