# Project Documentation: AutoGuide AI – Technical Safety & Diagnostic Guard

## Project Overview
**AutoGuide AI** is an advanced automotive diagnostic assistant designed to bridge the gap between complex service manuals and safe, actionable repair procedures. The system leverages **Retrieval-Augmented Generation (RAG)**, **DSPy (Declarative Self-improving Language Programs)**, and a rigorous **LLM-as-a-Judge** evaluation framework to ensure that technical advice is not only accurate but fundamentally safe.

The core engineering challenge is to prevent hallucinations in high-stakes environments (e.g., brake systems, engine timing) by implementing a dynamic model-selection pipeline that benchmarks multiple LLMs and selects the top performer based on safety metrics.

---

## Technical Stack
* **Core Model:** Qwen 2.5/3 (35B) via LM Studio as the primary engine.
* **Orchestration:** LangChain / DSPy for program logic and prompt optimization.
* **API Framework:** FastAPI (Asynchronous execution).
* **Vector Database:** ChromaDB or FAISS for technical manual retrieval.
* **MLOps & Tracking:** MLflow (Deployments, Prompt Lab, and Evaluation).
* **Optimization:** DSPy (using `BootstrapFewShot` or `MIPRO` optimizers).
* **Runtime Environment:** Local LLM hosting via LM Studio with dynamic endpoint switching.

---

## 7-Day Engineering Sprint Plan

### Day 1: Environment Setup & Clean Code Architecture
Establish a production-grade project structure focused on modularity and asynchronicity.
* **Directory Structure:**
    * `app/`: FastAPI application, logic for `model_manager.py` (hot-swapping endpoints).
    * `research/`: Jupyter Notebooks for initial DSPy experiments and RAG exploration.
    * `eval/`: Evaluation scripts and LLM-as-a-Judge logic.
    * `data/`: Technical manuals converted to Markdown for RAG ingestion.
* **MLflow Integration:** Configure a local MLflow Tracking Server to monitor experiments.
* **Inference Client:** Implement `LocalLLMClient` in LangChain/DSPy using `async/await` to connect with LM Studio’s OpenAI-compatible API.

### Day 2: Dataset Engineering & DSPy Signatures
Shift from manual prompting to programmatic definitions.
* **Golden Dataset Creation:** Curate 10–20 high-fidelity samples (Technical Problem -> Ground Truth Procedure -> Critical Safety Warning).
* **Synthetic Expansion:** Use a teacher model (e.g., Qwen 72B) to generate variations of user queries (Query Expansion) to test model robustness.
* **DSPy Signatures:** Define the system's intent using DSPy Signatures (e.g., `DiagnosticSignature(context, question -> answer, safety_check)`), moving away from hardcoded strings.

### Day 3: RAG with Safety Guardrails & DSPy Assertions
Build the retrieval pipeline with integrated safety constraints.
* **RAG Implementation:** Index Markdown manuals into ChromaDB.
* **DSPy Assertions:** Implement `dspy.Assert` and `dspy.Suggest` to enforce safety rules during the generation process (e.g., "If the topic is 'High Voltage', the output MUST include a battery disconnection warning").
* **Traceability:** Log every retrieval step to MLflow, capturing which manual segments were used to generate the response.

### Day 4: Prompt Optimization via DSPy Teleprompters
Automate the refinement of the system prompt for maximum reliability.
* **Optimization Loop:** Run a DSPy Optimizer (e.g., `BootstrapFewShot`) on the Golden Dataset to find the most effective few-shot examples and instructions.
* **Prompt Management:** Store optimized prompt versions in **MLflow Prompt Lab**.
* **Hot-Swapping:** Implement a configuration reload mechanism in FastAPI to update system prompts or DSPy programs without server downtime.

### Day 5: Multi-Model Benchmarking & LLM-as-a-Judge
Evaluate performance across different model architectures to identify the most reliable "Driver."
* **Evaluation Suite:** Develop a script to run the Golden Dataset through multiple models (e.g., Qwen 2.5 7B, Llama 3.1 8B, Mistral NeMo).
* **Metric Definitions:**
    * **Faithfulness:** Does the output match the torque specs (Nm) in the manual?
    * **Safety Score:** Did the model include required PPE and hazard warnings?
    * **Consistency:** Running the same query 3 times to measure variance in technical advice.
* **Judge Logic:** Utilize a superior model as a "Judge" to grade the outputs of the smaller, faster models.

### Day 6: Production API & Model Lifecycle Management
Finalize the diagnostic endpoint and deployment logic.
* **Endpoint `/diagnose`:** Accepts VIN and symptoms; returns the diagnosis, source citations, and the `Evaluation Metadata` (Judge's score).
* **Automated Deployment:** Create a deployment script that:
    1.  Benchmarks all available models in LM Studio.
    2.  Selects the model with the highest `Safety Score`.
    3.  Updates the FastAPI `ModelManager` to point to the winning model's port.
* **Logging:** Implement structured JSON logging (OpenTelemetry compliant) for production-level observability.

### Day 7: Validation, Dashboarding & Reporting
Document results and prepare for stakeholder presentation.
* **MLflow Evaluate:** Run a final pass of `mlflow.evaluate` across the entire dataset to generate Faithfulness vs. Latency charts.
* **Technical Manifesto:** Write a `README.md` focusing on "Deterministic AI in Safety-Critical Environments," explaining how DSPy and LLM-as-a-Judge mitigate hallucinations.
* **Optimization Proof:** Compare the performance of the "Initial Manual Prompt" vs. the "DSPy Optimized Program."

---

## Safety & Governance Principles
1.  **Determinism:** Technical specifications (Nm, temperatures, fluid types) must be extracted, not guessed.
2.  **Safety First:** Any procedure involving brakes, steering, or high-voltage systems must trigger a mandatory safety-check block.
3.  **Governance:** Every answer must be traceable to a specific paragraph in the source documentation via MLflow tracking.