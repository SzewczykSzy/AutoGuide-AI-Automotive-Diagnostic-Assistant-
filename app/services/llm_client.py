from email import message

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.output_parsers import StrOutputParser
import logging
 
from dotenv import load_dotenv

load_dotenv()

class LocalLLMClient:
    def __init__(self, base_url: str = "http://localhost:1234/v1",
                 api_key: str = "not-needed",
                 temperature: float = 0.1,
                 streaming: bool = False):
        
        self.llm = ChatOpenAI(
            base_url=base_url,
            api_key=api_key,
            model="qwen-3",
            temperature=temperature,
            streaming=streaming,
            max_retries=2
        )

        self.chain = self.llm | StrOutputParser()

    async def generate_diagnosis(self, prompt: str) -> str:
        try:
            messages = [
                SystemMessage(content="You are an expert automotive diagnostic assistant. Provide detailed analysis based on the symptoms described."),
                HumanMessage(content=prompt)
            ]

            response = await self.chain.ainvoke(messages)
            return response
        
        except Exception as e:
            logging.error(f"Error generating diagnosis: {e}")
            return "An error occurred while generating the diagnosis. Please try again later."

    async def stream_diagnosis(self, prompt: str):
        messages = [HumanMessage(content=prompt)]
        async for chunk in self.chain.astream(messages):
            yield chunk 