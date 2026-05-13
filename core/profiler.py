import time
from langchain_core.callbacks import BaseCallbackHandler

class LatencyCallbackHandler(BaseCallbackHandler):
    def __init__(self):
        self.start_time = 0
        self.first_token_time = 0
        self.end_time = 0
        self.token_count = 0

    def on_llm_start(self, serialized, prompts, **kwargs):
        self.start_time = time.perf_counter()
        print(f"⏱️ LLM Started...")

    def on_llm_new_token(self, token: str, **kwargs):
        if self.token_count == 0:
            self.first_token_time = time.perf_counter()
            ttft = (self.first_token_time - self.start_time) * 1000
            print(f"\n⚡ Time to First Token (TTFT): {ttft:.2f}ms")
        self.token_count += 1

    def on_llm_end(self, response, **kwargs):
        self.end_time = time.perf_counter()
        total_latency = (self.end_time - self.start_time) * 1000
        # Inter-Token Latency (Avg time between tokens)
        if self.token_count > 1:
            itl = (self.end_time - self.first_token_time) / (self.token_count - 1) * 1000
        else:
            itl = 0
        
        print(f"\n🏁 Total Latency: {total_latency:.2f}ms")
        print(f"🏎️ Avg Inter-Token Latency: {itl:.2f}ms")