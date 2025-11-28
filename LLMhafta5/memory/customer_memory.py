from typing import Dict, Any
import json
import os

CUSTOMER_DB_FILE = 'data/customer_data.json'

class CustomerProfileMemory:
    def __init__(self):
        if not os.path.exists(CUSTOMER_DB_FILE):
             self.profiles = {}
        else:
            with open(CUSTOMER_DB_FILE, 'r') as f:
                self.profiles = json.load(f)

    def get_profile(self, customer_id: str) -> Dict[str, Any]:
        """Müşteri profilini getirir."""
        return self.profiles.get(customer_id, {
            "id": customer_id,
            "preferred_style": "resmi ve çözüm odaklı",
            "past_categories": ["Yeni Müşteri"],
            "satisfaction_rate": 0.0
        })
            
    def get_profile_context(self, customer_id: str) -> str:
        """Agent/Chain için string formatında profil bilgisi sağlar."""
        profile = self.get_profile(customer_id)
        return (
            f"MÜŞTERİ PROFİLİ: ID {profile['id']}, "
            f"Tercih Edilen İletişim Stili: {profile['preferred_style']}, "
            f"Geçmiş Sorunlar: {', '.join(profile['past_categories'])}, "
            f"Memnuniyet: {profile['satisfaction_rate']:.2f}/5.0"
        )