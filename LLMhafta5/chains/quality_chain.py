from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
import json
from typing import Dict

class QualityCheck(BaseModel):
    quality_score: int = Field(description="Yanıtın 1-10 arası profesyonellik, doğruluk ve empati skoru.")
    improvement_suggestions: str = Field(description="Yanıtın nasıl iyileştirilebileceğine dair öneriler (eğer skor < 8 ise).")
    is_safe: bool = Field(description="Yanıtın şirket politikalarına ve etik kurallara uygun olup olmadığı.")

class QualityControlChain:
    def __init__(self, llm: ChatOpenAI):
        template = (
            "Aşağıdaki müşteri destek yanıtını, verilen analizi ve müşteri mesajını dikkate alarak kontrol et. "
            "Profesyonellik, doğruluk ve uygunluk açısından değerlendir. Sadece ve sadece JSON formatında çıktı ver."
            "\n\nANALİZ:\n{analysis}"
            "\n\nÜRETİLEN YANIT:\n{generated_response}"
            "\n\nJSON ŞEMASI:\n{json_schema}"
        )
        prompt = PromptTemplate(
            input_variables=["analysis", "generated_response", "json_schema"],
            template=template
        )
        self.chain = LLMChain(llm=llm, prompt=prompt)

    def run(self, analysis: Dict, generated_response: str) -> dict:
        json_schema = json.dumps(QualityCheck.model_json_schema())
        response = self.chain.invoke({
            "analysis": str(analysis),
            "generated_response": generated_response,
            "json_schema": json_schema
        })
        try:
            return json.loads(response.get('text', '{}'))
        except:
            return {"quality_score": 5, "improvement_suggestions": "JSON parsing hatası.", "is_safe": False}