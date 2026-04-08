#Manual Memory Inclusion

from chains.interviewer import create_interview_chain_with_memory
from memory.conversation import create_memory
from langchain_core.messages import HumanMessage, AIMessage

def run_interview_with_memory():

    #create memory instances and chain with memory
    memory = create_memory()
    interviewer = create_interview_chain_with_memory(memory)

    # set up the config
    config = {
        "interview_type": "Technical Python",
        "level": "senior",
        "focus_area": "FUndamentals of python and design patterns",
    }

    print("--"*50)
    print("AI interview Coach")
    print("--"*50)
    print("Type 'quit' to exit, 'history' to see conversation\n")

    #Initial Prompt
    user_input = "Please Start the Interview."

    while True:
        response = interviewer.invoke({
            **config,
            "input": user_input
        })

        memory.add_user_message(user_input)
        memory.add_ai_message(response)

        print(f"\nInterviewer Jemmie: {response}\n")

        #Get user input
        user_input = input("Your Response: ")

        if user_input.lower() == 'quit':
            break
        elif user_input.lower() == 'history':
            print("\n--- Conversation History ---")
            for msg in memory.messages:
                role = "You" if isinstance (msg, HumanMessage) else "Interviewer"
                print(f"{role}:{msg.content}")
            print("--- End History ---")
            user_input = input("You: ")
    
    print("\nInterview complete!")
    return memory

if __name__ == "__main__":
    run_interview_with_memory()

