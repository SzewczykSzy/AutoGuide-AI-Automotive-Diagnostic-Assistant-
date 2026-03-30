from langchain_openai import ChatOpenAI
 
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

    def get_model(self) -> ChatOpenAI:
        return self.llm