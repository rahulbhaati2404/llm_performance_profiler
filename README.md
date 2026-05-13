# 📊 LLM Performance Profiler

A local observability tool built with **LangChain** and **Ollama** to measure the performance of Small Language Models (SLMs).

## 🚀 Key Features
- **TTFT Tracking:** Measures Time to First Token.
- **Throughput Analysis:** Calculates real-time Tokens Per Second (TPS).
- **Token Distribution:** Analyzes the ratio between prompt and completion tokens.
- **Streaming Support:** Live performance metrics during generation.

## 🛠️ Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Ensure Ollama is running: `ollama pull llama3.2:3b`
3. Run the profiler: `python main.py`

## 📈 Performance Benchmarks
- **Target TTFT:** < 200ms
- **Target TPS:** > 20 tokens/sec