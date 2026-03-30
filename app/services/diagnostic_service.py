import mlflow
from langchain_core.prompts import ChatPromptTemplate

from app.models.schemas import DiagnosticRequest, DiagnosticResponse
from app.core.mlflow_provider import mlflow_provider
from app.services.llm_client import LocalLLMClient


class AutoGuideService:
    def __init__(self, llm_client: LocalLLMClient):
        model = llm_client.get_model()
        self.structured_llm = model.with_structured_output(DiagnosticResponse)
        self.mlflow = mlflow_provider

        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", (
                "You are an expert automotive diagnostic assistant. "
                "CRITICAL: Always generate the 'analysis' field first, then 'safety_alerts', and finally 'required_tools'. "
                "Provide detailed, professional, and empathetic analysis for the driver but short and concise"
            )),
            ("human", (
                "Vehicle: {brand} {model} ({year}, {mileage}km)\n"
                "Driver Experience: {experience_level}\n"
                "Symptoms: {symptoms}"
            ))
        ])

        self.chain = self.prompt_template | self.structured_llm

    async def diagnose_full(self, request: DiagnosticRequest) -> DiagnosticResponse:
        print("Starting full diagnosis...")
        input_data = {
            "brand": request.vehicle.brand,
            "model": request.vehicle.model,
            "year": request.vehicle.year,
            "mileage": request.mileage,
            "experience_level": request.experience_level.value,
            "symptoms": request.symptoms
        }

        with mlflow.start_run(run_name=f"Full_{request.vehicle.brand}"):

            response = await self.chain.ainvoke(input_data)
            
            return response

    