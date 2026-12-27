# AI DevOps Junction – Official Documentation

A centralized collection of official technical documentation for learning, developing, deploying, securing and operating AI applications.

**Purpose:** Use vendor documentation as the primary technical reference throughout the AI learning roadmap.

---

# 1. AI Platforms and Model Providers

## 1.1 OpenAI

Topics:
- LLM APIs
- Model selection
- Prompt engineering
- Embeddings
- Function calling
- Agents
- MCP integrations
- AI evaluation

Documentation:
- https://developers.openai.com/api/docs/
- https://developers.openai.com/api/docs/guides/embeddings
- https://developers.openai.com/api/docs/guides/tools
- https://developers.openai.com/api/docs/guides/agents-api/overview

## 1.2 Anthropic

Topics:
- Claude models
- Messages API
- Prompt engineering
- Tool calling
- AI agents
- MCP integrations

Documentation:
- https://platform.claude.com/docs/
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

## 1.3 Google Gemini

Topics:
- Gemini models
- Generative AI APIs
- Multimodal AI
- Function calling
- Embeddings

Documentation:
- https://aistudio.google.com/docs

## 1.4 Microsoft Foundry

Topics:
- Enterprise AI development
- Model catalog
- AI agents
- Model evaluation
- AI governance
- Azure AI integration

Documentation:
- https://learn.microsoft.com/en-us/azure/foundry/

---

# 2. Machine Learning and Deep Learning

## 2.1 PyTorch

Topics:
- Neural Networks
- Tensor Operations
- Deep Learning
- Model Training
- GPU Computing

Documentation:
- https://docs.pytorch.org/docs/stable/index.html
- https://docs.pytorch.org/tutorials/

## 2.2 TensorFlow

Topics:
- Deep Learning
- Neural Networks
- Model Development
- Model Training
- Model Deployment

Documentation:
- https://www.tensorflow.org/learn

## 2.3 Scikit-learn

Topics:
- Machine Learning
- Classification
- Regression
- Clustering
- Model Evaluation

Documentation:
- https://scikit-learn.org/stable/user_guide.html

---

# 3. Large Language Models and Open-Source AI

## 3.1 Hugging Face

Topics:
- Transformers
- LLMs
- Tokenizers
- Datasets
- Model Training
- Fine-tuning
- Model Inference
- Open-source models

Documentation:
- https://huggingface.co/docs
- https://huggingface.co/docs/transformers/
- https://huggingface.co/docs/datasets/
- https://huggingface.co/docs/tokenizers/

## 3.2 Ollama

Topics:
- Local LLM execution
- Model management
- Model APIs
- Local inference
- AI application integration

Documentation:
- https://docs.ollama.com/

## 3.3 vLLM

Topics:
- High-performance inference
- Model serving
- GPU optimization
- Distributed inference
- Production LLM serving

Documentation:
- https://docs.vllm.ai/

---

# 4. Prompt Engineering and AI Application Development

## 4.1 Prompt Engineering

Documentation:
- https://developers.openai.com/api/docs/guides/prompt-engineering
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview

Topics:
- Prompt design
- System instructions
- Few-shot prompting
- Structured outputs
- Prompt optimization
- Context management

## 4.2 LangChain

Topics:
- LLM integration
- Prompt templates
- Model interfaces
- Tool calling
- Retrieval
- Application development

Documentation:
- https://docs.langchain.com/oss/python/langchain/overview

## 4.3 LangGraph

Topics:
- Stateful workflows
- Agent orchestration
- Multi-step execution
- Human-in-the-loop
- Multi-agent applications

Documentation:
- https://docs.langchain.com/oss/python/langgraph/overview

## 4.4 LlamaIndex

Topics:
- Document ingestion
- Data connectors
- RAG
- Retrieval
- Knowledge assistants
- Agent development

Documentation:
- https://developers.llamaindex.ai/python/

---

# 5. Embeddings and Vector Databases

## 5.1 Chroma

Topics:
- Vector storage
- Embeddings
- Similarity search
- Metadata filtering
- RAG implementation

Documentation:
- https://docs.trychroma.com/docs/overview/introduction

## 5.2 Qdrant

Topics:
- Vector search
- Semantic search
- Hybrid search
- Vector indexing
- Production retrieval

Documentation:
- https://qdrant.tech/documentation/

## 5.3 FAISS

Topics:
- Vector similarity search
- Efficient indexing
- Nearest-neighbor search

Documentation:
- https://faiss.ai/

## 5.4 PostgreSQL pgvector

Topics:
- Vector storage in PostgreSQL
- Similarity search
- Indexing
- Hybrid database applications

Documentation:
- https://github.com/pgvector/pgvector

---

# 6. RAG Architecture

Topics:
- Retrieval-Augmented Generation
- Document ingestion
- Chunking
- Embeddings
- Indexing
- Retrieval
- Reranking
- Hybrid search
- Advanced RAG

Reference documentation:

- LangChain RAG: https://docs.langchain.com/oss/python/langchain/rag
- LlamaIndex: https://developers.llamaindex.ai/python/
- Chroma: https://docs.trychroma.com/docs/overview/introduction
- Qdrant: https://qdrant.tech/documentation/

---

# 7. AI Agents and MCP

## 7.1 Model Context Protocol

Topics:
- MCP architecture
- MCP clients
- MCP servers
- Resources
- Prompts
- Tools
- Transports
- Authentication
- Security

Official documentation:
- https://modelcontextprotocol.io/docs/getting-started/intro

## 7.2 OpenAI Agents and MCP

Documentation:
- https://developers.openai.com/api/docs/guides/agents-api/overview
- https://developers.openai.com/api/docs/guides/agents-api/tools/mcp

## 7.3 Anthropic Tool Use

Documentation:
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview

## 7.4 Hugging Face Agents

Documentation:
- https://huggingface.co/docs/hub/en/agents-overview

---

# 8. AI Evaluation and Testing

## 8.1 Ragas

Topics:
- RAG evaluation
- Faithfulness
- Answer relevance
- Context precision
- Context recall

Documentation:
- https://docs.ragas.io/

## 8.2 DeepEval

Topics:
- LLM testing
- Evaluation metrics
- Test datasets
- Hallucination detection
- Custom evaluations

Documentation:
- https://docs.confident-ai.com/

## 8.3 Langfuse

Topics:
- LLM tracing
- Prompt management
- Evaluation
- Token tracking
- Cost monitoring

Documentation:
- https://langfuse.com/docs

## 8.4 Arize Phoenix

Topics:
- AI observability
- Tracing
- LLM evaluation
- RAG evaluation
- Debugging

Documentation:
- https://arize.com/docs/phoenix

---

# 9. AI Security and Governance

Topics:
- Prompt injection
- Data privacy
- Model security
- Access control
- AI governance
- Responsible AI
- Security evaluation
- AI application threat modeling

Reference resources:

- OWASP GenAI Security Project: https://genai.owasp.org/
- OWASP Top 10 for LLM Applications: https://genai.owasp.org/llm-top-10/
- Microsoft Responsible AI: https://www.microsoft.com/en-us/ai/responsible-ai
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework

---

# 10. MLOps and LLMOps

## 10.1 MLflow

Topics:
- Experiment tracking
- Model registry
- Model evaluation
- Model deployment
- LLM evaluation and tracing

Documentation:
- https://mlflow.org/docs/latest/

## 10.2 Kubeflow

Topics:
- ML pipelines
- Kubernetes-based ML
- Model training
- Workflow orchestration

Documentation:
- https://www.kubeflow.org/docs/

## 10.3 OpenTelemetry

Topics:
- Logs
- Metrics
- Distributed tracing
- Application observability

Documentation:
- https://opentelemetry.io/docs/

---

# 11. DevOps and Cloud-Native Infrastructure

## 11.1 Docker

Topics:
- Containerization
- Dockerfiles
- Image management
- Networking
- Volumes
- Container deployment

Documentation:
- https://docs.docker.com/

## 11.2 Kubernetes

Topics:
- Pods
- Deployments
- Services
- ConfigMaps
- Secrets
- GPU scheduling
- AI workload orchestration

Documentation:
- https://kubernetes.io/docs/

## 11.3 Terraform

Topics:
- Infrastructure as Code
- Cloud provisioning
- Infrastructure automation

Documentation:
- https://developer.hashicorp.com/terraform/docs

## 11.4 Prometheus and Grafana

Topics:
- Metrics collection
- Monitoring
- Dashboards
- Alerting
- AI service monitoring

Documentation:
- https://prometheus.io/docs/
- https://grafana.com/docs/

## 11.5 Azure DevOps

Topics:
- Azure Pipelines
- YAML pipelines
- REST API
- CI/CD
- Build and release automation

Documentation:
- https://learn.microsoft.com/en-us/azure/devops/
- https://learn.microsoft.com/en-us/rest/api/azure/devops/

---

# 12. Documentation Usage Guidelines

1. Prefer official vendor documentation.
2. Follow documentation matching the installed tool version.
3. Use quickstarts for initial hands-on exercises.
4. Refer to API references when developing applications.
5. Review security documentation before production deployment.
6. Record important implementation details in the corresponding learning module.
7. Verify links periodically because documentation URLs and product names can change.

---

**Goal:** Maintain one centralized technical reference library for the complete AI DevOps learning journey.

