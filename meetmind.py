
import os
from typing import List, Literal

import streamlit as st

from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough,
    RunnableBranch,
    RunnableLambda
)

# ---------------------------------
# 1. Load API key
# ---------------------------------

load_dotenv()

# First, check local .env file
api_key = os.getenv("GOOGLE_API_KEY")

# If not found, check Streamlit Cloud Secrets
if not api_key:
    try:
        api_key = st.secrets["GOOGLE_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    raise ValueError(
        "Google API key not found. Configure GOOGLE_API_KEY "
        "in your .env file or Streamlit Cloud Secrets."
    )

# ---------------------------------
# 2. Initialize Gemini
# ---------------------------------

model = init_chat_model(
    "gemini-3.5-flash-lite",
    model_provider="google_genai",
    api_key=api_key
)

# ---------------------------------
# 3. Define output schema
# ---------------------------------

class ActionItem(BaseModel):
    task: str = Field(
        description="The actionable task extracted from the meeting notes."
    )
    owner: str = Field(
        description="Person responsible. Use not_available if missing."
    )
    deadline: str = Field(
        description="Deadline mentioned. Use not_available if missing."
    )
    priority: Literal["High", "Medium", "Low"]


class MeetingActionItems(BaseModel):
    actions: List[ActionItem]


# ---------------------------------
# 4. Create output parser
# ---------------------------------

parser = PydanticOutputParser(
    pydantic_object=MeetingActionItems
)

# ---------------------------------
# 5. Create extraction prompt
# ---------------------------------

system_message = """
You are an intelligent meeting action item extraction assistant.

Extract actionable tasks from unstructured meeting notes.

Follow these rules strictly:

1. Extract only tasks actually mentioned or clearly implied.
2. Do not invent tasks, owners, or deadlines.
3. If the owner is missing, use "not_available".
4. If the deadline is missing, use "not_available".
5. Keep each task short and clear.
6. Priority must be High, Medium, or Low.
7. Use High when an explicit deadline is mentioned.
8. Use Medium when no deadline is mentioned.
9. Use Low only when the notes explicitly indicate low priority.
10. Do not treat general discussion as an action item.

Return the result in the required structured format.
"""

human_message = """
Meeting Notes:

{meeting_notes}

{format_instructions}
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_message),
    ("human", human_message)
])


# ---------------------------------
# 6. Handle Gemini response
# ---------------------------------

def extract_text(message):
    content = message.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return "".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict)
        )

    return str(content)


# ---------------------------------
# 7. Build extraction chain
# ---------------------------------

extraction_chain = (
    prompt
    | model
    | RunnableLambda(extract_text)
    | parser
)


# ---------------------------------
# 8. Parallel workflow
# ---------------------------------

parallel_chain = RunnableParallel(
    original_input=RunnablePassthrough(),
    extracted_actions=extraction_chain
)


# ---------------------------------
# 9. Conditional routing
# ---------------------------------

def has_high_priority(data):
    actions = data["extracted_actions"].actions

    return any(
        action.priority == "High"
        for action in actions
    )


high_priority_route = RunnableLambda(
    lambda data: {
        "route": "HIGH_PRIORITY_REVIEW",
        "actions": data["extracted_actions"]
    }
)

standard_priority_route = RunnableLambda(
    lambda data: {
        "route": "STANDARD_REVIEW",
        "actions": data["extracted_actions"]
    }
)

routing_chain = RunnableBranch(
    (has_high_priority, high_priority_route),
    standard_priority_route
)


# ---------------------------------
# 10. Main application function
# ---------------------------------

def process_meeting_notes(notes):

    if not notes or not notes.strip():
        raise ValueError("Please enter meeting notes.")

    input_data = {
        "meeting_notes": notes,
        "format_instructions": parser.get_format_instructions()
    }

    parallel_output = parallel_chain.invoke(input_data)

    routed_output = routing_chain.invoke(parallel_output)

    final_output = routed_output["actions"]

    return {
        "actions": [
            action.model_dump()
            for action in final_output.actions
        ]
    }


print("MeetMind AI engine loaded successfully!")
