import sys
from datetime import datetime, timezone

def rapor_olustur(konu: str, oncelik: str = "Normal") -> str:
    zaman = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return (
        f"[{zaman}] Konu: {konu} | Öncelik: {oncelik}\n"
        f"Durum: Public otomasyon üzerinden işlendi."
    )

if __name__ == "__main__":
    # Komut satırından veya GitHub Actions'tan gelen girdileri al
    konu_girdisi = sys.argv[1] if len(sys.argv) > 1 else "Genel Kontrol"
    oncelik_girdisi = sys.argv[2] if len(sys.argv) > 2 else "Normal"

    cikti = rapor_olustur(konu_girdisi, oncelik_girdisi)
    print(cikti)
