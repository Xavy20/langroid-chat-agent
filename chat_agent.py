"""Compare direct LLM calls and stateful conversational agents."""
import argparse
import os
import langroid as lr
import langroid.language_models as lm
from dotenv import load_dotenv

load_dotenv()
CHAT_MODEL = os.getenv("OPENAI_CHAT_MODEL", "gemini-2.5-flash")


def model_config():
    return lm.OpenAIGPTConfig(
        chat_model=CHAT_MODEL, max_output_tokens=500, temperature=0.7
    )


def direct_llm_chat(query1="Is 5 a prime number?", query2="What about 15?"):
    """Send independent queries without supplying conversation history."""
    llm = lm.OpenAIGPT(model_config())
    response1 = llm.chat(query1).message
    response2 = llm.chat(query2).message
    print(f"LLM Response 1: {response1}")
    print(f"LLM Response 2: {response2}")
    return response1, response2


def create_chat_agent():
    """Create an agent that manages conversation history."""
    return lr.ChatAgent(lr.ChatAgentConfig(
        name="Assistant", llm=model_config(),
        system_message="You are a helpful assistant."
    ))


def chat_with_agent(agent, message):
    """Extract text from the agent's response document."""
    return agent.llm_response(message).content


def interactive_chat_loop(agent):
    print("Chat started! Type 'quit' to exit.")
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            break
        if user_input.strip().lower() == "quit":
            break
        print(f"Assistant: {chat_with_agent(agent, user_input)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--direct", action="store_true")
    args = parser.parse_args()
    if args.direct:
        direct_llm_chat()
    else:
        interactive_chat_loop(create_chat_agent())


if __name__ == "__main__":
    main()
