# Architecture – Neural Network Training Loop

```mermaid
flowchart LR
    X["Input Features"] --> F["Forward Pass (Weighted Sum + Activation)"]
    F --> P["Prediction y_hat"]
    P --> L["Loss Function (Compare to Label y)"]
    L --> B["Backpropagation (Compute Gradients)"]
    B --> U["Optimizer Update Weights"]
    U -->|Next Epoch| F
```

**Navigation:** [Module 03 README](README.md) | [Notes](Notes.md)
