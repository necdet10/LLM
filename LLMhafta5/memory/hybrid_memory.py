from langchain.memory import ConversationSummaryBufferMemory, ConversationBufferWindowMemory
from langchain_openai import ChatOpenAI
from typing import Dict, Any

class HybridMemorySystem:
    def __init__(self, llm: ChatOpenAI):
        # 1. Ana Memory: Uzun konuşmaları özetler
        self.summary_memory = ConversationSummaryBufferMemory(
            llm=llm, 
            max_token_limit=500,
            memory_key="summary_context",
            input_key="customer_message"
        )
        
        # 2. Kısa Süreli Memory: Son 5 mesajı olduğu gibi saklar (Agent için)
        self.window_memory = ConversationBufferWindowMemory(
            k=5, 
            memory_key="window_history",
            input_key="customer_message",
            return_messages=True
        )

    def load_memory(self, inputs: Dict[str, Any]) -> str:
        """Chain'ler için tüm bağlamı birleştirir."""
        summary = self.summary_memory.load_memory_variables(inputs).get("summary_context", "Geçmiş özet yok.")
        window = self.window_memory.load_memory_variables(inputs).get("window_history", "Son 5 mesaj yok.")
        return f"ÖZET GEÇMİŞ: {summary}\nSON 5 MESAJ: {window}"

    def save_memory(self, inputs: Dict[str, Any], outputs: Dict[str, str]):
        """Yeni mesajları her iki memory'ye de kaydeder."""
        context_to_save = {
            "input": inputs.get("customer_message"), 
            "output": outputs.get("output")
        }
        self.summary_memory.save_context(context_to_save, outputs)
        self.window_memory.save_context(context_to_save, outputs)

    def report_status(self) -> Dict[str, Any]:
        """Memory durumunu raporlar."""
        return {
            "summary_token_count": len(self.summary_memory.buffer.split()),
            "window_message_count": len(self.window_memory.buffer_as_messages)
        }