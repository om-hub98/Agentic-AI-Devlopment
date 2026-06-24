import os
from langchain.agents import create_agent
from langchain.messages import AIMessage, HumanMessage
from langchain_ollama import ChatOllama
from langchain_openrouter import ChatOpenRouter
from langgraph.checkpoint.memory import InMemorySaver
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
print(f"Fetched OpenRouter API key from .env file" if OPENROUTER_API_KEY is not None else "API key not found")


# Initialize the OpenRouter model
llm_openrouter = ChatOpenRouter(
    model="openai/gpt-oss-120b:free",
    api_key=OPENROUTER_API_KEY
)

def main():
    conversation_history = []

    while True:
        user_input = input("Ask Question: ")
    
        messages = [HumanMessage(content=user_input)]

        conversation_history.append(HumanMessage(content=user_input))

        #print(f"Conversation history : {conversation_history}")

        result = llm_openrouter.invoke(conversation_history)

        conversation_history.append(AIMessage(content=result.content))

        print(f"AI Answer: {result.content}")
        print(f"Metadata: {result.usage_metadata}")

        print("You can ask another question or type 'exit' to quit.")
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting the program.")
            break


        
        print("\n---\n")
        
if __name__ == "__main__":
    main()