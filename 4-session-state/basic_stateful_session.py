"""
Basic Stateful Session Example for Google ADK
This module demonstrates how to create and manage stateful conversations
using Google's Agent Development Kit (ADK) with in-memory session management.
"""

import uuid
from dotenv import load_dotenv
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from qa_agent import qa_agent

# Load environment variables (e.g., API keys)
load_dotenv()

# Initialize in-memory session service
# This service maintains conversation state between user interactions
session_service_statful = InMemorySessionService()

# Define initial state with user information and preferences
# This state persists throughout the conversation
initial_state = {
    "user_name": "Alice",
    "user_preferences": """
        I like to play pool, Disc Golf, and Snooker.
        My favorite food is italian.
        My favorite TV show is The Big bang Theory.
""",
}   

# Session configuration
# APP_NAME: Identifier for the application
# USER_ID: Unique identifier for the user
# SESSION_ID: Unique identifier for this conversation session
APP_NAME = "Alice Bot"
USER_ID = "alice_in_wonderland"
SESSION_ID = str(uuid.uuid4())  # Generate a random UUID for the session

# Create a new session with initial state
# This associates the user preferences with the conversation
stateful_session = session_service_statful.create_session(
    app_name=APP_NAME,
    user_id=USER_ID,
    session_id=SESSION_ID,
    state=initial_state,
)

# Log session creation
print("Created a New Session")
print(f"\tSession ID {SESSION_ID}")

# Initialize the Runner
# Runner manages the conversation flow between user and agent
# - agent: The QA agent that processes messages
# - app_name: Application identifier
# - session_service: Service that maintains conversation state
runner = Runner(
    agent=qa_agent,
    app_name=APP_NAME,
    session_service=session_service_statful,
)

# Prepare new message structure for the conversation
new_message = types.Content(
    role="user",  # Specify the message is from the user
    parts=[types.Part(text="What is Alice's favorite TV show?")]  # The actual question
)

# Process the message through the runner
# This loop handles the conversation flow and responses
for event in runner.run(
    user_id=USER_ID,
    session_id=SESSION_ID,
    new_message=new_message,
):
    # Check if this is the final response from the agent
    if event.is_final_response():
        if event.content and event.content.parts:
            print(f"Final response:{event.content.parts[0].text}")

# Examine the session state after conversation
print("Session State Exploration")
session = session_service_statful.get_session(
    app_name=APP_NAME,
    user_id=USER_ID, 
    session_id=SESSION_ID
)

# Display the final state of the session
# This shows how the conversation affected the stored state
for key, value in session.state.items():
    print(f"{key}:{value}")