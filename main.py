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

# tools
def get_weather(city: str) -> str:
    """Get the weather for a specific city."""
    print(f"Fetching weather for {city}")
    return f"It's sunny in {city}!"

def sum_tool(a: int, b: int) -> int:
    """Sum two numbers."""
    print(f"Calculating sum of {a} and {b}")
    return a + b


# ***** LLM intialization ***** 
### 1 Using init_chat_model - generic LangChain model initialization

model = init_chat_model(
    model="qwen3:4b",
    model_provider="ollama",
    base_url="http://localhost:11434"
)


### 2. Using the ChatOllama and ChatOpenRouter classes directly provided by mdoel providers
# Initialize the Ollama model
llm_ollama = ChatOllama(
    model="qwen3:4b",
    base_url="http://localhost:11434"
)

# Initialize the OpenRouter model
llm_openrouter = ChatOpenRouter(
    model="openai/gpt-oss-120b:free",
    api_key=OPENROUTER_API_KEY
)

agent = create_agent(
    model=model,
    tools=[get_weather, sum_tool],
    #checkpointer=InMemorySaver(),
    system_prompt="You are a helpful assistant that provides information."
)


messages =[
    HumanMessage(content="What's the weather in Kolkata and also generate sum of 2 and 3?")
]

result = agent.invoke(
        {"messages": messages}
    )

def main():
    print("Welcome to the RAG project!")
    print("Agent result :", result['messages'])

    for msg in result["messages"]:
        # print(f"{message.type}: {message.content}")
        # print("------")
        # print("Usage Metadata :", message.usage_metadata)

        #if getattr(msg, '__class__', None).__name__ == 'AIMessage' or msg.get('type') == 'AIMessage':
        print(f"Type: {type(msg).__name__}")   # determines types of messages like HumanMessage, AIMessage, ToolMessage, etc. 

        if hasattr(msg, 'content'):
            print(f"Content: {msg.content}")

        # print AI Message content
        if isinstance(msg, AIMessage):
            print(f"AI Message Content: {msg.content}")

        if hasattr(msg, 'usage_metadata'):
            print(f"Usage Metadata: {msg.usage_metadata}")
        # content = getattr(msg, 'content', msg.get('content'))
        # metadata = getattr(msg, 'usage_metadata', msg.get('usage_metadata'))


    '''
    print("Agent response:", result["messages"][-1].content)
    print("******Usage Statistics : *****")
    print("Total Tokens Used:", result["usage"]["total_tokens"])
    '''



if __name__ == "__main__":
    main()
