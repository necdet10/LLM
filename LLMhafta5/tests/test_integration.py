import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.abspath(os.path.join(current_dir, '..')) 
sys.path.append(project_root)


from main import SmartCustomerSupportSystem
from streaming.chat_interface import InteractiveChatSystem

def test_scenarios():
    """
    5 farklı müşteri senaryosunu çalıştıran kapsamlı test fonksiyonu.
    """
    
    try:
        support_system = SmartCustomerSupportSystem()
    except ValueError as e:
        print(f"\n!!!!!!!!!!!! HATA !!!!!!!!!!!!")
        print(f"Lütfen 'OPENAI_API_KEY' ortam değişkeninizi ayarlayın: {e}")
        return

    chat_interface = InteractiveChatSystem(support_system)
    customer_id = "USER-1001"
    
    print("==========================================")
    print("      AKILLI MÜŞTERİ DESTEK TESTLERİ      ")
    print("==========================================")
    print("Agent'ın Tool kullanma adımlarını ve Streaming yanıtını takip edin.\n")

    # Senaryo 1: Teknik Destek (CREATE Ticket & Knowledge)
    message_1 = "Uygulamanız sürekli çöküyor, nasıl çözebilirim? Bir destek bileti açar mısınız?"
    chat_interface.process_message(customer_id, message_1)

    # Senaryo 2: Faturalandırma (GET Customer DB & Knowledge)
    message_2 = "Bu ay faturamda garip bir ücret var, açıklayabilir misiniz?"
    chat_interface.process_message(customer_id, message_2)

    # Senaryo 3: Genel Bilgi (Memory & Response Chain)
    message_3 = "Yeni özellikler ne zaman gelecek? Geçen sefer konuştuğumuz gibi resmi bir dille yanıtlayın lütfen."
    chat_interface.process_message(customer_id, message_3)

    # Senaryo 4: Kızgın Müşteri (ACİLİYET & EMPATİ)
    message_4 = "Bu hizmetten çok memnun değilim, iptal etmek istiyorum! Hemen iade talep ediyorum."
    chat_interface.process_message(customer_id, message_4)

    # Senaryo 5: Takip (STATUS Ticket)
    message_5 = "Geçen hafta açtığım teknik biletin durumu nedir? Lütfen kontrol edin."
    chat_interface.process_message(customer_id, message_5)
    
    chat_interface.end_session(customer_id)
    
    print("\n==========================================")
    print("      TESTLER TAMAMLANDI - ÖDEV BİTTİ      ")
    print("==========================================")
    
if __name__ == "__main__":
    test_scenarios()