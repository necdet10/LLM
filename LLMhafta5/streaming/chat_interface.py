from typing import Any, Dict
from .handlers import CustomerServiceStreamingHandler

class InteractiveChatSystem:
    def __init__(self, support_system: Any):
        self.support_system = support_system
        self.sessions = {} # customer_id: session_data

    def start_session(self, customer_id: str):
        """Müşteri için yeni bir sohbet oturumu başlatır."""
        if customer_id not in self.sessions:
            self.sessions[customer_id] = {
                "streaming_handler": CustomerServiceStreamingHandler(),
                "message_count": 0
            }
            print(f"--- Yeni Oturum Başlatıldı: Müşteri ID {customer_id} ---")
            
    def process_message(self, customer_id: str, message: str):
        """Müşteri mesajını işler ve streaming yanıtını başlatır."""
        if customer_id not in self.sessions:
            self.start_session(customer_id)
            
        session_data = self.sessions[customer_id]
        session_data["message_count"] += 1
        
        print(f"\n[Müşteri ({session_data['message_count']}]: {message}")
        print("--------------------------------------------------")
        
        result = self.support_system.handle_customer_request(
            customer_id=customer_id, 
            message=message,
            streaming_handler=session_data["streaming_handler"]
        )
        
        print("--------------------------------------------------")
        print("--- EK ANALİZ SONUÇLARI ---")
        print(f"✅ Analiz: Kategori: {result['analysis'].get('category')}, Aciliyet: {result['analysis'].get('urgency')}")
        print(f"✅ Kalite Skoru: {result['quality_check'].get('quality_score')}/10, Öneri: {result['quality_check'].get('improvement_suggestions')}")
        print(f"💾 Memory Durumu: Son {result['memory_status'].get('window_message_count')} mesaj, Özet Token: {result['memory_status'].get('summary_token_count')}")
        print("--------------------------------------------------")
        
        return result

    def end_session(self, customer_id: str):
        if customer_id in self.sessions:
            print(f"--- Oturum Sonlandırıldı: Müşteri ID {customer_id} ---")
            del self.sessions[customer_id]