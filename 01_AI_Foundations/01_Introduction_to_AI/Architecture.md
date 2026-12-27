# Module 01 - AI Architecture and Working Principles

## 1. Introduction

AI architecture describes the major components and processes involved in building and operating an AI system.

A typical AI system includes:

1. Data Sources
2. Data Collection
3. Data Preprocessing
4. AI Model
5. Training
6. Model Evaluation
7. Model Deployment
8. Inference
9. Monitoring and Feedback

## 2. High-Level AI Architecture

```mermaid
flowchart TD
    A[Data Sources] --> B[Data Collection]
    B --> C[Data Preprocessing]
    C --> D[AI Model Development]
    D --> E[Model Training]
    E --> F[Model Evaluation]
    F --> G{Performance Acceptable?}
    G -->|No| E
    G -->|Yes| H[Model Deployment]
    H --> I[Inference]
    I --> J[Output / Prediction]
    J --> K[Monitoring and Feedback]
    K --> C
```

## 3. Explanation of Each Component

### 3.1 Data Sources

Data can originate from:

- Databases
- Application logs
- Monitoring systems
- Images and videos
- APIs
- Sensors
- Historical records

DevOps example:

Application logs, Kubernetes events and CPU metrics.

### 3.2 Data Collection

Collect relevant information from different sources.

Example:

Collect historical Azure DevOps pipeline execution logs.

### 3.3 Data Preprocessing

Prepare collected data for model development.

Activities include:

- Removing duplicate records.
- Handling missing values.
- Cleaning inconsistent data.
- Converting data into suitable formats.
- Selecting relevant features.

### 3.4 AI Model

A model is a mathematical system that learns patterns from data or uses learned parameters to generate outputs.

Examples:

- Classification models.
- Regression models.
- Neural networks.
- Large Language Models.

### 3.5 Model Training

Training is the process through which a model learns patterns from training data by adjusting its parameters.

Example:

Train a model using historical infrastructure metrics to identify unusual resource patterns.

### 3.6 Model Evaluation

Evaluate how well the trained model performs.

Common evaluation metrics:

- Accuracy
- Precision
- Recall
- F1-score
- Mean Absolute Error

The correct metric depends on the problem.

### 3.7 Model Deployment

Make the trained model available for applications.

Possible deployment environments:

- Virtual machines.
- Docker containers.
- Kubernetes.
- Cloud AI platforms.

### 3.8 Inference

Inference means using a trained model to process new input and generate an output.

Example:

Provide current infrastructure metrics to a trained anomaly detection model.

### 3.9 Monitoring and Feedback

Monitor model performance and operational health.

Monitor:

- Response latency.
- Error rates.
- Resource utilization.
- Prediction quality.
- Data drift.
- Model drift.

## 4. AI Training vs Inference

| Training | Inference |
|---|---|
| Learns from data | Uses learned model parameters |
| Usually computationally intensive | Depends on model and workload |
| Updates model parameters | Generates predictions or outputs |
| Happens during model development or retraining | Happens when the application uses the model |

Important:

Using an existing LLM through an API is generally inference, not model training.

## 5. Traditional Software vs AI System Architecture

### Traditional Software

```mermaid
flowchart TD
    A[User Input] --> B[Application Logic]
    B --> C[Predefined Rules]
    C --> D[Output]
```

### AI-Based Software

```mermaid
flowchart TD
    A[User Input] --> B[AI Application]
    B --> C[Trained Model]
    C --> D[Prediction or Generated Output]
    D --> E[Validation]
    E --> F[Final Output]
```

## 6. AI Architecture in DevOps

Example: AI-powered CI/CD Failure Analyzer.

```mermaid
flowchart TD
    A[Azure DevOps Pipeline] --> B[Pipeline Failure]
    B --> C[Collect Build Logs]
    C --> D[Python AI Application]
    D --> E[AI Model / LLM]
    E --> F[Failure Analysis]
    F --> G[Root Cause Recommendation]
    G --> H[Engineer Review]
```

### Example Workflow

1. A pipeline fails during execution.
2. Logs are collected.
3. The application prepares the relevant log information.
4. An AI model analyzes the failure.
5. A possible root cause is generated.
6. The engineer reviews the recommendation.
7. An approved fix is implemented.

## 7. Important Architectural Concepts

| Concept | Description |
|---|---|
| Data Pipeline | Process for collecting and preparing data |
| Model Training | Learning patterns from data |
| Model Inference | Generating output using a model |
| Model Serving | Making a model available to applications |
| API Integration | Connecting applications to AI services |
| Model Monitoring | Tracking model performance and health |
| Feedback Loop | Using new information to improve the system |

## 8. Important Learning Points

- AI systems depend on data and models.
- Training and inference are different operations.
- Model evaluation is necessary before deployment.
- AI systems require continuous monitoring.
- AI output should be validated before critical actions.
- DevOps practices help make AI systems reliable and scalable.

## 9. Revision Questions

1. What are the major components of AI architecture?
2. What is data preprocessing?
3. Explain the model training process.
4. What is inference?
5. Why is model evaluation important?
6. What is model deployment?
7. How can AI architecture help DevOps engineers?

## Learning Status

Module: 01 - Introduction to AI

File: Architecture.md

Status: In Progress

