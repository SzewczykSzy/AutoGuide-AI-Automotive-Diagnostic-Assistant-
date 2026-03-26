from app.services.llm_client import LocalLLMClient
from langchain_core.prompts import ChatPromptTemplate

from app.models.schemas import DiagnosticRequest, DiagnosticResponse

class AutoGuideService:
    def __init__(self, llm_client: LocalLLMClient):
        self.llm_client = llm_client

        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", (
                "You are an expert automotive diagnostic assistant."
                "Provide detailed analysis based on the symptoms described."
            )),
            ("human", (
                "Vehicle Information: {brand} {model} ({year})\n"
                "Symptoms: {symptoms}\n"))
        ])

    async def diagnose(self, request: DiagnosticRequest) -> DiagnosticResponse:
        formatted_prompt = self.prompt_template.format(
            brand = request.vehicle.brand,
            model = request.vehicle.model,
            year = request.vehicle.year,
            symptoms = request.symptoms
        )

        diagnosis_text = await self.llm_client.generate_diagnosis(formatted_prompt)

        return diagnosis_text

    