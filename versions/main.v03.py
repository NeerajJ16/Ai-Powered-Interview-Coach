from chains.interviewer import create_interview_with_history
from langchain_core.messages import HumanMessage, AIMessage



def run_interview_with_memory():

    max_questions = 8
    question_count = 1
    
    interviewer = create_interview_with_history()

    config = {
        "interview_type": "technical python",
        "level": "mid",
        "focus_area": "Python Fundamentals and Best Practices"
    }

    session_id = "interview_001"

    print("--" * 50)
    print("AI Interview Coach")
    print("--" * 50)
    print("Type 'quit' to exit\n")

    # First question
    response = interviewer.invoke(
        {
            **config,
            "input": "Start the interview with the first question."
        },
        config={"configurable": {"session_id": session_id}}
    )
    print(f"\nInterviewer: {response}\n")

    while question_count < max_questions:
        user_input = input("You: ")

        if user_input.lower() == "quit":
            break

        question_count += 1

        response = interviewer.invoke(
            {
                **config,
                "input": user_input
            },
            config={"configurable": {"session_id": session_id}}
        )

        print(f"\nInterviewer: {response}\n")

    print("\nInterviewer: Thank you. That concludes the interview.")


if __name__ == "__main__":
    run_interview_with_memory()

