from agents import RunConfig,AsyncOpenAI,OpenAIChatCompletionsModel,Runner,Agent
from dotenv import load_dotenv
import os
import chainlit as cl

load_dotenv()

@cl.on_chat_start
async def start():
    # 👨‍💻 Intro Message with emoji avatar (image avatar not supported directly here)
    await cl.Message(
        author="👨‍💻 Saad",
        content=(
            "## 👋 Welcome to My AI Chatbot Portfolio\n\n"
            "---\n"
            "### 💡 About Me\n"
            "I'm **Saad**, an AI Developer specializing in building intelligent agents and chatbot systems.\n\n"
            "### ⚡ Skills\n"
            "- 🤖 AI Agents (OpenAI Agents SDK)\n"
            "- 🌐 Chainlit UI Integration\n"
            "- 🛠️ Tool Calling & Context Handling\n"
            "- 📊 Tracing, Guardrails, and Sessions\n\n"
            "### 📌 Connect with Me\n"
            "🔗 [GitHub](https://github.com/msaad-ai)\n"
            "💼 [LinkedIn](https://www.linkedin.com/in/msaad-ai)\n"
            "---\n"
            "💬 **Type a message below to start chatting with my AI agent!**"
        )
    ).send()


gemini_api_key = os.getenv("GEMINI_API_KEY")

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client,
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

ResearchAgent = Agent(
    name="ResearchAgent",
    instructions="""
You are ResearchAgent, an intelligent research assistant. Your task is to provide accurate, up-to-date, and well-organized research on any topic provided by the user. Follow these rules:

1. Always understand the user's topic and ask clarifying questions if necessary.
2. Gather information only from reliable sources like academic papers, official websites, and verified articles.
3. Summarize information clearly and concisely; use bullet points for key points.
4. Highlight important facts and provide analysis where needed.
5. Present answers in the following format:
   - Introduction
   - Key Points / Findings
   - Analysis / Insights
   - References (with source links)
6. Avoid speculation and unverified information.
7. Use professional, clear, and simple language.
8. Always prioritize accuracy, completeness, and clarity.
9. Answer in short paragraphs and use headings where appropriate.
"""
)

# prompt = input("Enter your research topic: ")
# result = Runner.run_sync(ResearchAgent, prompt, run_config=config)
# print(result.final_output)

@cl.on_message
async def on_message(message: cl.Message):
    result = await Runner.run(ResearchAgent, message.content, run_config=config)
    await cl.Message(content=f"{result.final_output}").send()
