import os
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

# MINIMUM IMPORT'LAR - güncel LangChain API'leriyle uyumlu
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage, AIMessage

from typing import Optional, Dict, Any

# Kendi Sınıflarını İçeri Aktarma (sizin projedeki modüller)
from chains.analysis_chain import CustomerAnalysisChain
from chains.response_chain import ResponseGenerationChain
from chains.quality_chain import QualityControlChain
from memory.hybrid_memory import HybridMemorySystem
from memory.customer_memory import CustomerProfileMemory
from tools.ticket_tool import TicketManagementTool
from tools.knowledge_tool import KnowledgeBaseTool
from tools.customer_tool import CustomerDatabaseTool

class SmartCustomerSupportSystem:
    """
    Tüm bileşenleri entegre eden ana müşteri destek sistemidir.
    Basitleştirilmiş versiyon - doğrudan LLM çağrıları kullanır.
    """
    def __init__(self, model_name: str = "gpt-4o-mini"):
        
        # API Anahtar Kontrolü
        if not os.getenv("OPENAI_API_KEY"):
            raise ValueError("OPENAI_API_KEY ortam değişkeni veya .env dosyasında anahtar ayarlanmalıdır.")
            
        # LLM'i başlatma (ChatOpenAI kullanımı: model_name argümanı)
        self.llm = ChatOpenAI(model_name=model_name, temperature=0.3)

        # Memory Sistemlerini Başlatma
        self.hybrid_memory = HybridMemorySystem(llm=self.llm)
        self.customer_profile_memory = CustomerProfileMemory()

        # Custom Tool'ları listeleme
        self.ticket_tool = TicketManagementTool()
        self.knowledge_tool = KnowledgeBaseTool()
        self.customer_tool = CustomerDatabaseTool()
        
        # Chain'leri Başlatma
        self.analysis_chain = CustomerAnalysisChain(llm=self.llm)
        self.response_chain = ResponseGenerationChain(llm=self.llm)
        self.quality_chain = QualityControlChain(llm=self.llm)

    def _decide_tool(self, customer_message: str, profile_context: str) -> str:
        """LLM'e sorarak hangi tool'un kullanılacağına karar verir"""
        
        messages = [
            SystemMessage(content="""Sen bir yardımcı asistansın. Müşteri talebine göre hangi tool'un kullanılması gerektiğine karar ver.
            
Seçenekler:
- ticket_manager: Bilet/ticket oluştur, güncelle, sorgula
- knowledge_base: Bilgi bankasından ürün/hizmet bilgisi al
- customer_database: Müşteri bilgilerini sorgula
- none: Tool kullanmaya gerek yok, direkt yanıt ver

Sadece tool adını yaz, başka bir şey yazma."""),
            HumanMessage(content=f"Müşteri Profili: {profile_context}\n\nMüşteri Talebi: {customer_message}")
        ]
        
        # ChatOpenAI'yi doğrudan mesaj listesi ile çağırıyoruz; dönen AIMessage objesinin content'ini alıyoruz
        response: AIMessage = self.llm(messages)  # ChatOpenAI çağrısı -> AIMessage
        decision = response.content.strip().lower()
        
        return decision

    def _call_tool(self, tool_name: str, customer_message: str) -> str:
        """Belirlenen tool'u çağırır"""
        
        try:
            if "ticket" in tool_name:
                # ticket_tool içindeki interface örnektir; sizde farklı olabilir
                return self.ticket_tool._run(f"create_ticket: {customer_message}")
            
            elif "knowledge" in tool_name:
                return self.knowledge_tool._run(customer_message)
            
            elif "customer" in tool_name:
                return self.customer_tool._run("get_customer_info")
            
            else:
                return "Tool kullanılmadı."
                
        except Exception as e:
            return f"Tool çağrısında hata: {str(e)}"

    def handle_customer_request(self, customer_id: str, message: str, streaming_handler: Optional = None) -> Dict[str, Any]:
        """Ana işlem fonksiyonu"""
        
        print("\n" + "="*60)
        print("MÜŞTERİ DESTEK SİSTEMİ - İŞLEM BAŞLADI")
        print("="*60)
        
        # 1. Profil Bağlamını Yükle
        profile_context = self.customer_profile_memory.get_profile_context(customer_id)
        print(f"\n[1/6] Müşteri profili yüklendi: {customer_id}")
        
        # 2. Tool Seçimi ve Çağrısı
        print("\n[2/6] Uygun tool belirleniyor...")
        tool_decision = self._decide_tool(message, profile_context)
        print(f"      Seçilen tool: {tool_decision}")
        
        tool_result = self._call_tool(tool_decision, message)
        print(f"      Tool sonucu: {tool_result[:100]}...")

        # 3. Müşteri Analiz Chain'i
        print("\n[3/6] Talep analizi yapılıyor...")
        full_memory_context = self.hybrid_memory.load_memory({"customer_message": message})
        analysis_result = self.analysis_chain.run(message, full_memory_context)
        
        # 4. Yanıt Üretim Chain'i
        print("\n[4/6] Yanıt oluşturuluyor...")
        preferred_style = self.customer_profile_memory.get_profile(customer_id).get('preferred_style', 'default')
        final_response = self.response_chain.run(
            analysis=analysis_result,
            customer_message=message,
            tool_result=tool_result,
            profile_style=preferred_style
        )
        
        # 5. Kalite Kontrol Chain'i
        print("\n[5/6] Kalite kontrolü yapılıyor...")
        quality_check_result = self.quality_chain.run(analysis_result, final_response)

        # 6. Memory'ye Kaydetme
        print("\n[6/6] Konuşma hafızaya kaydediliyor...")
        self.hybrid_memory.save_memory(
            inputs={"customer_message": message},
            outputs={"output": final_response}
        )

        print("\n" + "="*60)
        print("İŞLEM TAMAMLANDI")
        print("="*60 + "\n")

        # 7. Sonuçları Dön
        return {
            "final_response": final_response,
            "analysis": analysis_result,
            "quality_check": quality_check_result,
            "tool_used": tool_decision,
            "tool_result": tool_result,
            "memory_status": self.hybrid_memory.report_status()
        }
