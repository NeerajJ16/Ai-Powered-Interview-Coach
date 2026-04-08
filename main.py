from chains.interviewer import create_interview_with_history
from chains.evaluator import create_evaluation_chain, create_report_generator


def run_interview_with_memory():

    max_questions = 8
    question_count = 1

    transcript = []
    scores = []

    interviewer = create_interview_with_history()
    evaluator, parser = create_evaluation_chain()
    report_generator, report_parser = create_report_generator()

    config = {
        "interview_type": "technical data analysis",
        "level": "mid",
        "focus_area": "Data Analysis and Reporting using SQL"
    }

    session_id = "interview_001"

    print("--" * 50)
    print("AI Interview Coach")
    print("--" * 50)
    print("Type 'quit' to exit\n")

    # FIX 1: Capture the first question so it can be passed to the evaluator
    response = interviewer.invoke(
        {
            **config,
            "input": "Start the interview with the first question."
        },
        config={"configurable": {"session_id": session_id}}
    )
    current_question = response  
    print(f"\nInterviewer: {response}\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "quit":
            break

        feedback = evaluator.invoke({
            "question": current_question,
            "level": config["level"],
            "answer": user_input,
            "format_instructions": parser.get_format_instructions()
        })

        scores.append(feedback.score)

        transcript.append(f"Q: {current_question}")
        transcript.append(f"A: {user_input}")

        # FIX 2: Print per-answer feedback so the candidate sees it in real time
        print(f"\n--- Feedback (Score: {feedback.score}/10) ---")
        print(f"Understanding : {feedback.understanding}")
        print(f"Communication : {feedback.communication}")
        print(f"Strengths     : {feedback.strengths}")
        print(f"Improvements  : {feedback.improvements}")

        # FIX 3: Surface the evaluator's follow-up question when one is provided,
        #         instead of silently discarding it. The interviewer chain still
        #         drives the conversation; this is shown as an optional hint.
        if feedback.follow_up_question:
            print(f"Follow-up hint: {feedback.follow_up_question}")
        print("-" * 40)

        question_count += 1

        if question_count > max_questions:
            break
        
        response = interviewer.invoke(
            {
                **config,
                "input": user_input
            },
            config={"configurable": {"session_id": session_id}}
        )
        current_question = response
        print(f"\nInterviewer: {response}\n")


    print("\nInterviewer: Thank you. That concludes the interview.")

    final_report = report_generator.invoke({
        "position": config["focus_area"],
        "level": config["level"],
        "interview_type": config["interview_type"],
        "transcript": "\n".join(transcript),
        "scores": scores,
        "format_instructions": report_parser.get_format_instructions()
    })

    print("\n===== FINAL REPORT =====")
    print(f"Overall Score      : {final_report.overall_score}/10")
    print(f"Recommendation     : {final_report.recommendation}")
    print(f"Summary            : {final_report.summary}")
    print(f"\nTechnical Skills   : {final_report.technical_skills}/10")
    print(f"Communication      : {final_report.communication_skills}/10")
    print(f"Problem Solving    : {final_report.problem_solving}/10")

    print("\nStrengths:")
    for s in final_report.strengths:
        print(f"  - {s}")

    print("\nAreas to Improve:")
    for a in final_report.areas_to_improve:
        print(f"  - {a}")

    # FIX 4: Print suggested_topics_to_study — was in the model but never printed
    print("\nSuggested Topics to Study:")
    for t in final_report.suggested_topics_to_study:
        print(f"  - {t}")


if __name__ == "__main__":
    run_interview_with_memory()