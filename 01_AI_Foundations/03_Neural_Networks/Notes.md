# Notes – Neural Networks and How AI Learns

## 1. Anatomy of One Neuron

A neuron computes a weighted sum of inputs, adds a bias, and passes the result through an activation function:

$$z = w_1 x_1 + w_2 x_2 + \dots + w_n x_n + b, \quad \hat{y} = \sigma(z)$$

- **Inputs ($x_i$):** Features (e.g., lines changed, failed unit tests, off-hours deploy).
- **Weights ($w_i$):** Learned importance of each feature.
- **Bias ($b$):** Baseline threshold offset.
- **Activation ($\sigma$):** Adds non-linearity (e.g., step function, Sigmoid, ReLU, GELU).

## 2. How Learning Happens (4-Step Loop)

1. **Forward pass:** Compute prediction $\hat{y}$ from input $x$.
2. **Loss function:** Measure how wrong $\hat{y}$ is compared to true label $y$.
3. **Backpropagation:** Compute how much each weight contributed to the error (gradients via chain rule).
4. **Gradient descent:** Nudge weights slightly opposite the gradient: $w \leftarrow w - \eta \cdot \frac{\partial L}{\partial w}$ (where $\eta$ is the **learning rate**).

Repeat across the dataset for multiple **epochs** until loss stops improving on unseen validation data.

## 3. Why Modern LLMs Are Just Bigger Versions of This

Deep neural networks stack dozens or hundreds of layers of neurons with matrix multiplications, attention layers, and billions of parameters — trained with the exact same gradient descent idea on massive GPU clusters.

**Navigation:** [Module 03 README](README.md) | [Architecture](Architecture.md)
