from google.adk.agents import Agent

qa_agent=Agent(
    name="qa_agent",
    model="gemini-2.0-flash",
    description="Question Answering Agent",
    instruction="""
    You are helpful assistant that answers question about  the user's preference.

    here is some information about the user
    Name:
    {user_name}
    Preference:
    {user_preferences}
    
""",
)
