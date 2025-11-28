from langchain.tools import BaseTool
from typing import Optional, Type
from pydantic import BaseModel, Field

class CustomerDBInput(BaseModel):
    customer_id: str = Field(description="Müşteri ID'si.")
    action: str = Field(description="Yapılacak işlem: GET (bilgi al), UPDATE (bilgi güncelle), HISTORY (geçmiş etkileşim al).")

class CustomerDatabaseTool(BaseTool):
    name = "customer_db"
    description = "Müşteri bilgilerini (abonelik durumu, iletişim, geçmiş şikayet özeti) sorgular ve günceller. Sadece 'GET', 'UPDATE' veya 'HISTORY' aksiyonlarını kullan."
    args_schema: Type[BaseModel] = CustomerDBInput

    def _run(self, customer_id: str, action: str = "GET") -> str:
        action = action.upper()
        if action == "GET":
            return f"DB SONUCU: Müşteri {customer_id} bilgileri: Premium abone, 2 yıldır üye. Son memnuniyet skoru: 3.5/5.0."
        elif action == "UPDATE":
            return f"BAŞARILI: Müşteri {customer_id}'nin iletişim bilgileri güncellendi."
        elif action == "HISTORY":
            return f"DB SONUCU: Müşteri {customer_id} geçmiş etkileşimlerinin özeti: Son 6 ayda 1 teknik, 2 fatura sorunu. Teknik sorun TICKET-123 hala açık."
        else:
            return f"HATA: Geçersiz aksiyon ({action}). Aksiyon 'GET', 'UPDATE', 'HISTORY' olmalı."