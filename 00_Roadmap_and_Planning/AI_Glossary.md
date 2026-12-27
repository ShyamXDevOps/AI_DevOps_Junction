# AI DevOps Junction – AI Technical Glossary

A structured dictionary of Artificial Intelligence, Machine Learning, Generative AI, LLMs, RAG, AI Agents, MCP, MLOps, LLMOps and AIOps terminology.

Each term includes a simple explanation, technical meaning and practical relevance.

---

# 1. Artificial Intelligence Fundamentals

| Term | Full Form | Explanation |
|---|---|---|
| AI | Artificial Intelligence | Technology that enables machines to perform tasks requiring human-like intelligence. |
| ML | Machine Learning | A branch of AI where systems learn patterns from data. |
| DL | Deep Learning | A branch of ML that uses multi-layer neural networks. |
| GenAI | Generative AI | AI that generates new content such as text, images, code and audio. |
| NLP | Natural Language Processing | Technology that enables computers to understand and process human language. |
| CV | Computer Vision | AI technology that enables computers to analyze images and videos. |
| ANN | Artificial Neural Network | A computational model inspired by biological neural networks. |
| AGI | Artificial General Intelligence | A hypothetical form of AI with broad, general-purpose intellectual capabilities. |

# 2. Machine Learning Terminology

| Term | Explanation |
|---|---|
| Dataset | A collection of data used for training, validation or testing. |
| Training | The process of learning patterns from data. |
| Inference | Using a trained model to produce predictions or outputs. |
| Supervised Learning | Learning from labeled training data. |
| Unsupervised Learning | Finding patterns in data without predefined labels. |
| Reinforcement Learning | Learning through actions, rewards and feedback. |
| Feature | An input variable used by a machine learning model. |
| Label | The expected output associated with a training example. |
| Classification | Predicting a category or class. |
| Regression | Predicting a continuous numerical value. |
| Overfitting | When a model learns training data too closely and performs poorly on unseen data. |
| Underfitting | When a model fails to learn important patterns from its training data. |
| Epoch | One complete pass through the training dataset. |
| Loss Function | A mathematical measure of model prediction error. |
| Gradient Descent | An optimization algorithm used to minimize model loss. |

# 3. Generative AI and LLM Terminology

| Term | Full Form / Meaning | Explanation |
|---|---|---|
| LLM | Large Language Model | A model trained to understand and generate language. |
| SLM | Small Language Model | A smaller language model designed for more resource-efficient use cases. |
| Token | A unit of text processed by a language model. |
| Tokenization | Breaking text into tokens. |
| Context Window | The amount of input and conversation context a model can process. |
| Transformer | A neural network architecture used by modern LLMs. |
| Attention | A mechanism that helps models focus on relevant information. |
| Self-Attention | A mechanism for relating different tokens within a sequence. |
| Prompt | Input instructions or information provided to an AI model. |
| System Prompt | Instructions that establish the model's role and behavior. |
| Temperature | A parameter that influences randomness in generated output. |
| Top-P | A sampling parameter that limits token selection using cumulative probability. |
| Inference | Generating model output from an input. |
| Hallucination | An AI-generated statement that is false, unsupported or fabricated. |
| Fine-tuning | Further training a pretrained model for a specific task or behavior. |
| Pretraining | Initial large-scale model training on a broad dataset. |
| Multimodal AI | AI that can process or generate multiple types of data, such as text, images and audio. |
| Open-weight Model | A model whose trained weights are publicly available under its distribution terms. |

# 4. RAG and Vector Database Terminology

| Term | Full Form / Meaning | Explanation |
|---|---|---|
| RAG | Retrieval-Augmented Generation | A technique that retrieves external information and supplies it to an LLM to generate an answer. |
| Embedding | A numerical representation of data in vector space. |
| Vector | An ordered collection of numerical values. |
| Vector Database | A database designed to store and search vector embeddings. |
| Similarity Search | Finding vectors that are similar to a query vector. |
| Cosine Similarity | A mathematical measure of the similarity between two vectors. |
| Chunking | Dividing large documents into smaller pieces. |
| Indexing | Organizing documents or vectors to support efficient retrieval. |
| Retriever | A component that retrieves relevant information. |
| Reranking | Reordering retrieved results according to relevance. |
| Semantic Search | Searching based on meaning rather than exact keyword matching. |
| Hybrid Search | Combining keyword-based and vector-based retrieval. |
| Grounding | Supporting AI responses with relevant source information. |
| Metadata | Additional information associated with stored documents or chunks. |

# 5. AI Agents and MCP Terminology

| Term | Full Form / Meaning | Explanation |
|---|---|---|
| AI Agent | An AI system that uses a model and tools to perform tasks toward a goal. |
| Agentic AI | AI systems designed to carry out multi-step tasks with varying degrees of autonomy. |
| Tool Calling | A model requesting an external tool or function to perform an operation. |
| Function Calling | A structured mechanism for requesting application functions. |
| Agent Loop | A repeated cycle of reasoning, tool execution and observation. |
| Agent Memory | Information retained or retrieved to support future interactions. |
| Orchestration | Coordinating multiple agents, tools or workflow steps. |
| Multi-Agent System | A system involving multiple cooperating agents. |
| MCP | Model Context Protocol | An open protocol for connecting AI applications with external tools and data sources. |
| MCP Client | The component that connects to an MCP server. |
| MCP Server | A component that exposes tools, resources or prompts through MCP. |
| Human-in-the-Loop | A workflow requiring human review or approval. |

# 6. AI Evaluation and Observability

| Term | Explanation |
|---|---|
| Evals | Systematic evaluations used to measure AI application quality and performance. |
| Evaluation Dataset | A collection of test inputs and expected or reference outputs. |
| Faithfulness | Whether an answer is supported by the retrieved context. |
| Answer Relevance | Whether an answer addresses the user's question. |
| Context Precision | How relevant the retrieved information is. |
| Context Recall | How much of the relevant information is retrieved. |
| Tracing | Recording the execution path of an AI application. |
| Observability | Understanding system behavior through logs, metrics and traces. |
| Latency | Time taken to produce a response. |
| Throughput | Amount of work processed within a given time. |
| Token Usage | Number of tokens consumed by model requests and responses. |
| Guardrails | Controls used to constrain and validate AI inputs and outputs. |
| Prompt Injection | An attack that attempts to manipulate AI instructions through untrusted input. |

# 7. AI Operations and Deployment

| Term | Full Form / Meaning | Explanation |
|---|---|---|
| MLOps | Machine Learning Operations | Practices for developing, deploying and maintaining ML systems. |
| LLMOps | Large Language Model Operations | Practices for developing, deploying, monitoring and maintaining LLM applications. |
| AIOps | Artificial Intelligence for IT Operations | Applying AI and analytics to IT operations and automation. |
| Model Serving | Making a trained model available for inference requests. |
| Model Registry | A system for managing model versions and metadata. |
| Model Drift | Changes in model performance caused by changes in data or environments. |
| Quantization | Reducing numerical precision to improve model efficiency and reduce resource requirements. |
| GPU | Graphics Processing Unit | Hardware commonly used to accelerate AI computations. |
| Inference Engine | Software responsible for executing model inference. |
| Checkpoint | A saved model state that can be restored or reused. |
| Model Versioning | Tracking different versions of models. |
| CI/CD | Continuous Integration and Continuous Delivery/Deployment. |
| AI Gateway | An intermediary layer managing access to AI model providers and services. |

# 8. AI Security and Governance

| Term | Explanation |
|---|---|
| Responsible AI | Designing and using AI systems responsibly. |
| AI Governance | Policies and controls for managing AI systems and their risks. |
| Data Privacy | Protecting personal and sensitive information. |
| PII | Personally Identifiable Information. |
| Red Teaming | Adversarial testing to identify weaknesses in an AI system. |
| Input Validation | Checking user input before processing it. |
| Output Validation | Checking model responses before using them. |
| Least Privilege | Giving systems only the permissions necessary to perform their tasks. |
| Model Supply Chain | The models, datasets, dependencies and components used to build AI systems. |

# 9. DevOps and AI Integration

| Term | Explanation |
|---|---|
| AI-Powered CI/CD | Using AI to assist with pipeline analysis, optimization and automation. |
| Intelligent Log Analysis | Using AI to interpret and summarize operational logs. |
| Root Cause Analysis (RCA) | Identifying the underlying cause of an incident or failure. |
| Anomaly Detection | Identifying unusual patterns in system behavior. |
| Predictive Monitoring | Using historical and current data to anticipate possible issues. |
| Automated Remediation | Automatically applying approved corrective actions. |
| Infrastructure as Code (IaC) | Managing infrastructure through machine-readable configuration files. |
| AI Copilot | An AI assistant that helps developers or operators with engineering tasks. |

---

# 10. Important Learning Rule

Whenever a new AI term is introduced:

1. Understand its full form.
2. Learn its simple meaning.
3. Understand its technical working.
4. Identify where it is used.
5. Find a real-world DevOps example.
6. Add the term to this glossary.

**Note:** This glossary is a living document. New terminology will be added as we complete each learning phase.

---

**Navigation:** [Master README](../README.md) | [AI Learning Roadmap](AI_Learning_Roadmap.md) | [Learning Tracker](Learning_Tracker.md) | [Certification Roadmap](Certification_Roadmap.md)
