from langchain.tools import BaseTool
from typing import Optional, Type
from pydantic import BaseModel, Field

class TicketInput(BaseModel):
    action: str = Field(description="Yapılacak işlem: CREATE, UPDATE, STATUS, LIST.")
    ticket_id: Optional[str] = Field(description="İşlem yapılacak bilet ID'si (STATUS ve UPDATE için).")
    details: Optional[str] = Field(description="Yeni bilet veya güncelleme detayları (CREATE ve UPDATE için).")

class TicketManagementTool(BaseTool):
    name = "ticket_manager"
    description = "Destek bileti oluşturur, günceller, durumunu kontrol eder ve müşterinin açık biletlerini listeler. Sadece 'CREATE', 'UPDATE', 'STATUS' veya 'LIST' aksiyonlarını kullan."
    args_schema: Type[BaseModel] = TicketInput

    def _run(self, action: str, ticket_id: Optional[str] = None, details: Optional[str] = None) -> str:
        action = action.upper()
        if action == "CREATE" and details:
            new_id = f"TICKET-{hash(details) % 999}"
            return f"BAŞARILI: Yeni destek bileti oluşturuldu. ID: {new_id}. Müşteriye bu ID'yi ver."
        elif action == "STATUS" and ticket_id:
            status_map = {"TICKET-123": "Açık, teknik ekibe atandı. Tahmini çözüm: 2 saat", "TICKET-999": "Çözüldü"}
            status = status_map.get(ticket_id, f"Bilet ID {ticket_id} bulunamadı.")
            return f"Bilet ID {ticket_id} durumu: {status}"
        elif action == "LIST":
             return "Müşterinin açık biletleri: TICKET-123 (Uygulama çökmesi - Açık), TICKET-546 (Fatura hatası - Beklemede)."
        else:
            return f"HATA: Geçersiz aksiyon ({action}) veya eksik parametre."