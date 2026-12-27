# Interview Questions – Module 03: Neural Networks

### 1. Explain backpropagation without heavy math.
After the model makes a wrong prediction, we measure the error (loss) and trace backward layer by layer to assign "blame" (gradients) to each weight. Then the optimizer nudges those weights slightly so the error shrinks next time.

### 2. Why do GPUs matter so much for Deep Learning?
Neural networks perform millions/billions of parallel matrix multiplications. CPUs excel at sequential branching; GPUs have thousands of cores designed for massive parallel arithmetic.

### 3. Why separate training, validation, and test datasets?
To detect overfitting honestly: train on **train**, tune hyperparameters/epochs on **validation**, and measure true unseen generalization once on **test**.

**Navigation:** [Module 03 README](README.md) | [Quiz 01](Quizzes/Quiz_01.md)
