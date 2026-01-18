import sys

def simulated_llm_response(prompt: str) -> str:
    """
    A simple function to simulate an LLM response based on the prompt.
    """
    prompt = prompt.lower()
    if "hello" in prompt or "hi" in prompt:
        return "Hello there! How can I assist you today?"
    elif "time" in prompt:
        return f"I can't check the current time, but I can process your text. Try asking me about a topic!"
    elif "exit" in prompt or "quit" in prompt:
        return "Goodbye! The application will now shut down."
    else:
        return f"You asked about: '{prompt}'. As a simple model, I don't have a deep answer, but thanks for the input!"

def main():
    """
    The main application loop for the simple LLM simulator.
    """
    print("Welcome to the Simple LLM Simulator.")
    print("Type 'exit' or 'quit' to end the session.")
    print("-" * 30)

    while True:
        try:
            # Use sys.stdout.write and flush for immediate printing without a newline
            sys.stdout.write("Prompt > ")
            sys.stdout.flush()

            prompt = sys.stdin.readline().strip()

            if not prompt:
                continue

            if prompt.lower() in ("exit", "quit"):
                print(simulated_llm_response(prompt))
                break

            response = simulated_llm_response(prompt)
            print(f"LLM: {response}\n")

        except KeyboardInterrupt:
            print("\nExiting application...")
            break
        except EOFError:
            print("\nExiting application...")
            break

if __name__ == "__main__":
    main()
