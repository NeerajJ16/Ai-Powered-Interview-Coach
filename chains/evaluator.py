from pydantic import BaseModel, Field
from typing import List, Optional
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

MODEL = "gemma4:31b-cloud"
TEMPERATURE= 0.8

class AnswerFeedback(BaseModel):
    score: int = Field(
        description="Score from 1-10 (1=poor,10=excellent)",
        ge=1,
        le=10
    )
 
    understanding: Optional[str] = Field(
        description="Assessment of Conceptual Understanding",
        default="No assessment provided"
    )
 
    communication: Optional[str] = Field(
        description="How well did they explain their answer",
        default="No assessment provided"
    )
 
    strengths: Optional[str] = Field(
        description="Specific things that the candidate did well",
        default="None identified"
    )
 
    improvements: Optional[str] = Field(
        description="Specific areas to improve",
        default="None identified"
    )
 
    follow_up_question: Optional[str] = Field(
        description="A follow-up question to probe deeper",
        default=None
    )
 



class InterviewReport(BaseModel):
    """Final interview evaluation report."""

    overall_score: int = Field(ge=1, le=10)
    recommendation: str = Field(
        description="hire / maybe / no_hire"
    )
    summary: str = Field(
        description="2-3 sentence overall assessment"
    )

    technical_skills: int = Field(ge=1, le=10)
    communication_skills: int = Field(ge=1, le=10)
    problem_solving: int = Field(ge=1, le=10)
    strengths: List[str]
    areas_to_improve: List[str]
    suggested_topics_to_study: List[str]


def create_evaluation_chain():
    
    parser = PydanticOutputParser(pydantic_object=AnswerFeedback) #Forces LLM to return structured JSON matching your model

    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an expert interview evaluator.

            Evaluate the candidate's answer.

            IMPORTANT:
            - Return ONLY a valid JSON object
            - DO NOT wrap the output inside any extra keys like "evaluation"
            - The JSON must match EXACTLY this schema:

            {format_instructions}

                    - For fields like "improvements" and "strengths", always return a string.
            If there is nothing to say, return "None identified" — never return null.
                    
            Question: {question}
            Level: {level}
            """),
                    ("human", "Candidate's answer: {answer}")
        ])

    llm = ChatOllama(model=MODEL, temperature=TEMPERATURE)

    chain = prompt | llm | parser

    return chain, parser


def create_report_generator():

    parser = PydanticOutputParser(pydantic_object=InterviewReport)
 
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are generating a final interview evaluation report.
        Based on the interview transcript below, provide a comprehensive assessment.
        Be fair, specific, and constructive.
        
        IMPORTANT:
        - Return ONLY a valid JSON object
        - DO NOT include any markdown, headers, bullet points, or extra explanation
        - DO NOT wrap output in keys like "report" or "evaluation"
        - The JSON must match EXACTLY this schema:
        
        {format_instructions}
        
        - "recommendation" must be exactly one of: hire / maybe / no_hire
        - "strengths", "areas_to_improve", "suggested_topics_to_study" must be JSON arrays of strings
        - All integer fields must be between 1 and 10
        - Never return null for any field
        
        Position: {position}
        Level: {level}
        Interview type: {interview_type}
        """),
                ("human", """Interview transcript:
        {transcript}
        
        Individual question scores: {scores}
        
        Generate the final report as a JSON object only.""")
            ])
 
    llm = ChatOllama(model=MODEL, temperature=TEMPERATURE)
    chain = prompt | llm | parser
 
    return chain, parser
 
