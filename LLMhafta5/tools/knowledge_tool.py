from langchain.tools import BaseTool
from typing import Optional, Type
from pydantic import BaseModel, Field

class KnowledgeInput(BaseModel):
    query: str = Field(description="Bilgi tabanında aranacak sorgu (örn: 'şifre sıfırlama', 'iade süresi').")
    category: Optional[str] = Field(description="Aramayı filtrelemek için kategori (örn: 'faturalandırma', 'teknik').")

class KnowledgeBaseTool(BaseTool):
    name = "knowledge_base"
    description = "Şirket bilgi tabanından ilgili makaleleri bulur ve en alakalı olanı döndürür."
    args_schema: Type[BaseModel] = KnowledgeInput

    def _run(self, query: str, category: Optional[str] = None) -> str:
        query_lower = query.lower()
        if "fatura" in query_lower or "ücret" in query_lower or (category and category.lower() == "billing"):
            return "BİLGİ TABANI SONUCU: Fatura İtiraz Süreçleri. Fatura itirazları 14 gün içinde yapılmalıdır."
        elif "çökme" in query_lower or "hata" in query_lower or (category and category.lower() == "teknik"):
            return "BİLGİ TABANI SONUCU: Uygulama Çözüm Adımları. 1. Önbelleği temizleyin. 2. Uygulamayı güncelleyin. 3. Cihazınızı yeniden başlatın."
        elif "iptal" in query_lower or "iade" in query_lower:
            return "BİLGİ TABANI SONUCU: İptal ve İade Politikası. İptal talepleri 30 gün içinde işleme alınır. Müşteri temsilcisine bağlanma gereklidir."
        else:
            return f"Sorgu '{query}' için bilgi tabanında ilgili makale bulunamadı."