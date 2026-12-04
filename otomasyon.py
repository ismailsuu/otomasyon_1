import sys
from datetime import datetime, timezone

GECERLI_ONCELIKLER = ["Dusuk", "Normal", "Acil"]

def rapor_olustur(konu: str, oncelik: str = "Normal") -> str:
    # Gelen metni temizleyip sadece izin verilen öncelikleri kabul et
    temiz_oncelik = oncelik.strip().capitalize()
    secilen_oncelik = temiz_oncelik if temiz_oncelik in GECERLI_ONCELIKLER else "Normal"

    zaman = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    uyari = " [DİKKAT: Acil kayıt]" if secilen_oncelik == "Acil" else ""

    return (
        f"[{zaman}] Konu: {konu} | Öncelik: {secilen_oncelik}{uyari}\n"
        f"Durum: Belirlenen kurallar çerçevesinde işlendi."
    )

if __name__ == "__main__":
    konu_girdisi = sys.argv[1] if len(sys.argv) > 1 else "Genel Kontrol"
    oncelik_girdisi = sys.argv[2] if len(sys.argv) > 2 else "Normal"
    print(rapor_olustur(konu_girdisi, oncelik_girdisi))
