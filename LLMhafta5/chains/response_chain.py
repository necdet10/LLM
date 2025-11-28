from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from typing import Dict

class ResponseGenerationChain:
    def __init__(self, llm: ChatOpenAI):
        template = (
            "Aşağıdaki analizi, müşteri mesajını ve varsa ilgili Tool bilgisini kullanarak, "
            "müşteri **profilindeki iletişim stiline ({profile_style})** uygun, profesyonel ve çözüm odaklı bir yanıt hazırla. "
            "Yanıtı doğrudan yazmaya başla."
            "\n\nANALİZ:\n{analysis}"
            "\n\nMÜŞTERİ MESAJI:\n{customer_message}"
            "\n\nTOOL/BİLGİ:\n{tool_result}"
            "\n\nPROFİL STİLİ:\n{profile_style}"
            "\n\nYANIT:"
        )
        prompt = PromptTemplate(
            input_variables=["analysis", "customer_message", "tool_result", "profile_style"],
            template=template
        )
        self.chain = LLMChain(llm=llm, prompt=prompt)

    def run(self, analysis: Dict, customer_message: str, tool_result: str, profile_style: str) -> str:
        response = self.chain.invoke({
            "analysis": str(analysis), 
            "customer_message": customer_message,
            "tool_result": tool_result,
            "profile_style": profile_style
        })
        return response.get('text', '')