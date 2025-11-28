from langchain.callbacks.base import BaseCallbackHandler
from typing import Any, Dict, List
import sys

class CustomerServiceStreamingHandler(BaseCallbackHandler):
    """LLM'den gelen token'ları gerçek zamanlı basan custom handler."""
    def __init__(self):
        self.full_response = ""

    def on_llm_start(self, serialized: Dict[str, Any], prompts: List[str], **kwargs: Any) -> None:
        """LLM çağrısı başladığında çalışır."""
        sys.stdout.write("🤖 [Asistan Yanıtı]: ")
        sys.stdout.flush()

    def on_llm_new_token(self, token: str, **kwargs: Any) -> None:
        """Her yeni token geldiğinde çalışır."""
        self.full_response += token
        sys.stdout.write(token)
        sys.stdout.flush() 

    def on_llm_end(self, response: Any, **kwargs: Any) -> None:
        """LLM çağrısı bittiğinde çalışır."""
        sys.stdout.write("\n\n")
        
    def get_full_response(self) -> str:
        return self.full_response