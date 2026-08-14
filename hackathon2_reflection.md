# Hackathon #2 Reflection — PipeGuard AI Team

### 1. How did your team divide the work (Forecasting vs. Optimization vs. Presentation)?
Our team split into three functional streams to maintain agility: one engineer owned the backend forecasting pipeline (designing the Isolation Forest and Random Forest classification models inside the AI engine), another developed the optimization math (integrating flow imbalance metrics and TimescaleDB data queries), and the final member focused on compiling the interactive Angular front-end dashboard and the executive pitch deck.

### 2. What was the biggest analytical hurdle?
The biggest hurdle was tuning the unsupervised anomaly classifier. We had to extract high-fidelity physics-based features (flow difference gradients and pressure drops) from noisy synthetic sensor data to distinguish true leakages (e.g., illegal tapping) from standard operational fluctuations (e.g., pump line switching) without causing operator alarm fatigue.

### 3. How did you ensure your final recommendation was actionable?
We bridged the gap between telemetry alerts and field action by embedding KPC's official Standard Operating Procedures (SOP-04) into a pgvector-based RAG system. This gives operators an immediate, contextual action plan (valve closure locations, isolation sequences, and safety protocols) alongside the alert, reducing response latency from hours to 90 seconds.

By combining real-time machine learning, time-series data optimizations, and instant RAG SOP compliance, we turned raw SCADA data into a fully actionable, high-ROI pipeline protection platform.
