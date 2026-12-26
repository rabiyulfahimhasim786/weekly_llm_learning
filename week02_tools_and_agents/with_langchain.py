"""The same agent using LangChain. Compare it with your own loop.

Run: python -m week02_tools_and_agents.with_langchain
"""
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.prompts import ChatPromptTemplate

from week02_tools_and_agents import college_tools


@tool
def get_attendance(student_id: int) -> dict:
    """Get a student's attendance percentage."""
    return college_tools.get_attendance(student_id)


@tool
def get_fee_balance(student_id: int) -> dict:
    """Get the fees a student still has to pay."""
    return college_tools.get_fee_balance(student_id)


def build_chain(model):
    """A chain always runs the same steps in the same order. There are no decisions."""
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a college assistant. Be brief."),
        ("human", "{question}"),
    ])
    return prompt | model


def build_agent(model):
    """An agent lets the model decide which tools to call, and when to stop."""
    return create_agent(
        model=model,
        tools=[get_attendance, get_fee_balance],
        system_prompt="You are a college assistant. Use the tools for facts about students.",
    )


if __name__ == "__main__":
    from aikit.llm import get_chat_model

    chat_model = get_chat_model()
    print("CHAIN:", build_chain(chat_model).invoke({"question": "What is a credit?"}).content)
    question = {"role": "user", "content": "What are student 101's attendance and pending fee?"}
    for message in build_agent(chat_model).invoke({"messages": [question]})["messages"]:
        print(f"{message.type.upper():6}", message.content or getattr(message, "tool_calls", ""))
