"""
Smart Chatbot Sistemi - 06 ve 07 Fonksiyonları Birleştirilmiş
"""

import os
import json
import random
from datetime import datetime, timedelta
from openai import OpenAI
from dotenv import load_dotenv

# 06 FunctionCallingChatbot'u import et
import importlib.util
spec = importlib.util.spec_from_file_location("function_calling", "06_function_calling.py")
function_calling = importlib.util.module_from_spec(spec)
spec.loader.exec_module(function_calling)
FunctionCallingChatbot = function_calling.FunctionCallingChatbot

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class SmartChatbot(FunctionCallingChatbot):
    def __init__(self):
        # 06'daki tüm fonksiyonları al
        super().__init__()
        
        # System message güncelle
        self.conversation_history[0]["content"] = """Sen çok yetenekli bir AI asistanısın. 
        Kullanıcılara yardım etmek için çeşitli araçları kullanabilirsin. 
        Her zaman dostça, yardımcı ve profesyonel ol. 
        Fonksiyon çağırımı yaptığında kullanıcıya ne yaptığını kısaca açıkla."""
        
        # 07'ye eklenen fonksiyonlar
        self.available_functions.update({
            "search_web": self.search_web,
            "set_reminder": self.set_reminder,
            "create_todo": self.create_todo,
            "get_random_fact": self.get_random_fact
        })
        
        # Ek veri yapıları
        self.todo_list = []
        self.reminders = []

    # -------------------------------
    # 07'ye özel fonksiyonlar
    # -------------------------------
    def search_web(self, query):
        search_results = {
            "python": "Python, güçlü ve popüler bir programlama dilidir. 1991'de Guido van Rossum tarafından geliştirildi.",
            "yapay zeka": "Yapay zeka, makinelerin insan benzeri düşünme yetenekleri göstermesidir. Machine learning ve deep learning alt dalları vardır.",
            "openai": "OpenAI, yapay zeka araştırmaları yapan şirkettir. ChatGPT ve GPT modelleri geliştirmiştir.",
            "javascript": "JavaScript, web geliştirme için kullanılan programlama dilidir. Hem frontend hem backend'de kullanılabilir."
        }
        query_lower = query.lower()
        for key in search_results:
            if key in query_lower:
                return {"query": query, "result": search_results[key], "status": "success", "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        return {"query": query, "result": f"'{query}' hakkında genel bilgiler bulunmaktadır. Daha spesifik arama yapmayı deneyin.", "status": "success", "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

    def set_reminder(self, message, time_minutes):
        reminder_time = datetime.now() + timedelta(minutes=time_minutes)
        reminder = {
            "id": len(self.reminders) + 1,
            "message": message,
            "time": reminder_time.strftime("%Y-%m-%d %H:%M"),
            "created": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        self.reminders.append(reminder)
        return {"status": "success", "message": f"Hatırlatıcı ayarlandı: '{message}' - {reminder['time']}'da", "reminder_id": reminder["id"], "total_reminders": len(self.reminders)}

    def create_todo(self, task, priority="medium"):
        todo_item = {
            "id": len(self.todo_list) + 1,
            "task": task,
            "priority": priority,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "completed": False
        }
        self.todo_list.append(todo_item)
        return {"status": "success", "message": f"Görev eklendi: '{task}' (Öncelik: {priority})", "todo_id": todo_item["id"], "total_todos": len(self.todo_list)}

    def get_random_fact(self, category="general"):
        facts = {
            "science": ["Bal hiç bozulmaz.", "Ahtapotların 3 kalbi ve mavi kanı vardır.", "Işık hızı saniyede yaklaşık 300,000 km'dir."],
            "technology": ["İlk bilgisayar virüsü 1986'da 'Brain' adıyla Pakistan'da yazıldı.", "QWERTY klavye düzeni yazı makinelerinin sıkışmasını önlemek için tasarlandı.", "Internet'in ilk web sitesi 1991'de yayınlandı."],
            "general": ["Penguenler monogamdır.", "Bananalar teknik olarak ot kabul edilir.", "İnsan beyni günde yaklaşık 70,000 düşünce üretir."]
        }
        category_facts = facts.get(category, facts["general"])
        selected_fact = random.choice(category_facts)
        return {"category": category, "fact": selected_fact, "status": "success", "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

    # -------------------------------
    # Fonksiyon tanımları 06 + 07
    # -------------------------------
    def get_function_definitions(self):
        parent_functions = super().get_function_definitions()
        new_functions = [
            {"name": "search_web", "description": "Web'de arama yapar", "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}},
            {"name": "set_reminder", "description": "Gelecek için hatırlatıcı ayarlar", "parameters": {"type": "object", "properties": {"message": {"type": "string"}, "time_minutes": {"type": "integer"}}, "required": ["message", "time_minutes"]}},
            {"name": "create_todo", "description": "Yapılacaklar listesine yeni görev ekler", "parameters": {"type": "object", "properties": {"task": {"type": "string"}, "priority": {"type": "string", "enum": ["low", "medium", "high"]}}, "required": ["task"]}},
            {"name": "get_random_fact", "description": "Rastgele ilginç bilgi verir", "parameters": {"type": "object", "properties": {"category": {"type": "string", "enum": ["science","technology","general"]}}}}
        ]
        return parent_functions + new_functions

    def get_conversation_summary(self):
        summary = super().get_conversation_summary()
        summary.update({"todo_count": len(self.todo_list), "reminder_count": len(self.reminders), "todos": self.todo_list, "reminders": self.reminders})
        return summary

# -------------------------------
# Demo ve interaktif mod
# -------------------------------
def main():
    print("🤖 Akıllı Chatbot (06 + 07) Demo\n")
    chatbot = SmartChatbot()
    
    demo_questions = [
        "Merhaba! Neler yapabilirsin?",
        "İstanbul ile Ankara arası yürüyerek kaç saat?",
        "19.06.1989 doğumlu birinin bugüne kadar kaç gün geçti?",
        "10 m kaç inch eder?",
        "Saat kaç?",
        "ABD beden 32, EU veya Japonya bedenine çevir",
        "Python hakkında arama yap",
        "30 dakika sonra toplantım olduğunu hatırlat",
        "Market alışverişi yapmayı yüksek öncelikli görev olarak ekle",
        "Bana ilginç bir teknoloji bilgisi ver"
    ]
    
    for question in demo_questions:
        print(f"🗣️ Kullanıcı: {question}")
        response = chatbot.chat(question)
        print(f"🤖 Bot: {response}\n")
        print("-"*70)
    
    # İnteraktif moda geçmek için:
    while True:
        user_input = input("Sen: ").strip()
        if user_input.lower() in ["quit","exit","çık"]:
            summary = chatbot.get_conversation_summary()
            print(f"\n📊 Konuşma Özeti: {summary}")
            break
        if user_input:
            response = chatbot.chat(user_input)
            print(f"🤖 Bot: {response}\n")

if __name__ == "__main__":
    main()
demo()
# -------------------------------
# Demo ve interaktif mod
# -------------------------------
def demo():
    print("🤖 Akıllı Chatbot (06 + 07) Demo Başlıyor...\n")
    print("Bu demo, 06'daki temel fonksiyonlar + 07'de eklenen özellikleri gösterir.\n")
    
    chatbot = SmartChatbot()
    
    demo_questions = [
        "Merhaba! Neler yapabilirsin?",
        "İstanbul ile Ankara arası yürüyerek kaç saat?",
        "19.06.1989 doğumlu birinin bugüne kadar kaç gün geçti?",
        "10 m kaç inch eder?",
        "Saat kaç?",
        "ABD beden 32, EU veya Japonya bedenine çevir",
        "Python hakkında arama yap",
        "30 dakika sonra toplantım olduğunu hatırlat",
        "Market alışverişi yapmayı yüksek öncelikli görev olarak ekle",
        "Bana ilginç bir teknoloji bilgisi ver"
    ]
    
    for question in demo_questions:
        print(f"🗣️ Kullanıcı: {question}")
        response = chatbot.chat(question)
        # Fonksiyon çağrısı varsa belirt
        last_msg = chatbot.conversation_history[-1]
        if last_msg.get("role") == "function":
            print(f"🔧 Fonksiyon çağrısı yapıldı: {last_msg['name']}")
            print(f"📦 Fonksiyon sonucu: {last_msg['content']}")
        print(f"🤖 Bot: {response}\n")
        print("-"*70)
    
    print("🎯 Demo tamamlandı! İstersen interaktif moda geçebilirsin.\n")
