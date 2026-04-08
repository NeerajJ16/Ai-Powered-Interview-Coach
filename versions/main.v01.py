from dotenv import load_dotenv
from chains.interviewer import create_interviewer_chain

def run_basic_interview():
    interviewer = create_interviewer_chain()

    config = {
        "interview_type": "technical Python",
        "level": "senior",
        "focus_area": "Python fundamentals, OOP, and best practices",
        "total_questions": 5,
    }

    print("=" * 50)
    print("AI Interview Coach - Basic Mode")
    print("=" * 50)
    print("Type 'quit' to exit\n")

    # Get first question
    response = interviewer.invoke({
        **config,
        "question_number": 1,
        "input": "Start the interview with your first question."
    })
    print(f"\nInterviewer: {response}\n")

    question_num = 1
    while question_num < config["total_questions"]:
        # Get candidate's answer
        answer = input("You: ")
        if answer.lower() == 'quit':
            break

        question_num += 1

        # Get next question (acknowledging previous answer)
        response = interviewer.invoke({
            **config,
            "question_number": question_num,
            "input": f"The candidate answered: {answer}\n\nAcknowledge briefly and ask question {question_num}."
        })
        print(f"\nInterviewer: {response}\n")

    print("\nInterview complete! Thank you for participating.")

if __name__ == "__main__":
    run_basic_interview()