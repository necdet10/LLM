from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
import json

class CustomerAnalysis(BaseModel):
    category: str = Field(description="Müşteri talebinin ana kategorisi (teknik, billing, genel, iptal, takip).")
    urgency: str = Field(description="Talebin aciliyeti (düşük, orta, yüksek, kritik).")
    tone: str = Field(description="Müşterinin mesajındaki baskın dil tonu (sakin, kızgın, meraklı, profesyonel).")

class CustomerAnalysisChain:
    def __init__(self, llm: ChatOpenAI):
        template = (
            "Müşterinin mesajını ve varsa geçmiş etkileşimlerini (memory) dikkate alarak detaylı analiz yap. "
            "Sadece ve sadece JSON formatında çıktı ver. JSON şeması: {json_schema}"
            "\n\nGEÇMİŞ:\n{memory}"
            "\n\nMÜŞTERİ MESAJI:\n{customer_message}"
        )
        prompt = PromptTemplate(input_variables=["customer_message", "memory", "json_schema"], template=template)
        self.chain = LLMChain(llm=llm, prompt=prompt)

    def run(self, customer_message: str, memory_context: str) -> dict:
        json_schema = json.dumps(CustomerAnalysis.model_json_schema())
        response = self.chain.invoke({"customer_message": customer_message, "memory": memory_context, "json_schema": json_schema})
        try:
            return json.loads(response.get('text', '{}'))
        except:
            return {"category": "genel", "urgency": "orta", "tone": "tanımsız"}