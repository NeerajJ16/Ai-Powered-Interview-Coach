from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

MODEL = "gemma3:4b"
TEMPERATURE= 0.8

INTERVIEWER_SYSTEM_PROMPT = """You are an expert technical interviewer.

Your role:
- Ask one clear, focused question at a time
- Reference previous answers when relevant
- Build on the conversation naturally
- Be professional but encouraging

Interview type: {interview_type}
Position level: {level}
Focus area: {focus_area}

Remember: You have access to the full conversation history.
Use it to avoid repeating questions and to ask follow-ups.
"""


def create_interview_chain_with_memory(memory):
    prompt =  ChatPromptTemplate.from_messages([
    ("system", INTERVIEWER_SYSTEM_PROMPT),
    MessagesPlaceholder(variable_name="history", optional=True),
    ("human","{input}")
    ])

    llm = ChatOllama(model=MODEL, temperature=TEMPERATURE)

    chain = (
        RunnablePassthrough.assign(
            history = lambda x: memory.messages
        )
        | prompt
        | llm
        | StrOutputParser()
    )

    return chain





