import json

# -----------------------------
# VERİLER
# -----------------------------

stok = {
    "kahve": 50,
    "cay": 40,
    "pasta": 20
}

fiyatlar = {
    "kahve": 30,
    "cay": 15,
    "pasta": 45
}

siparisler = []
musteriler = {}

# -----------------------------
# FONKSİYONLAR
# -----------------------------

# Sipariş ekleme
def siparis_ekle(musteri_adi, urun, adet):
    if urun not in stok:
        print("❌ Ürün yok!")
        return
    
    if stok[urun] < adet:
        print("❌ Yetersiz stok!")
        return

    toplam = fiyatlar[urun] * adet
    stok[urun] -= adet

    siparis = {
        "musteri": musteri_adi,
        "urun": urun,
        "adet": adet,
        "toplam": toplam
    }

    siparisler.append(siparis)

    # müşteri kaydı
    if musteri_adi not in musteriler:
        musteriler[musteri_adi] = []
    musteriler[musteri_adi].append(siparis)

    print(f"✅ {musteri_adi} siparişi eklendi")

# Günlük gelir
def gunluk_gelir():
    toplam = sum([s["toplam"] for s in siparisler])
    print(f"💰 Günlük gelir: {toplam} TL")
    return toplam

# Stok kontrol
def stok_kontrol():
    print("\n📦 Stok Durumu:")
    for urun, miktar in stok.items():
        print(f"{urun}: {miktar}")
        if miktar < 10:
            print(f"⚠️ {urun} azalıyor!")

# En çok satılan ürün
def en_cok_satilan():
    sayac = {}
    for s in siparisler:
        urun = s["urun"]
        sayac[urun] = sayac.get(urun, 0) + s["adet"]
    
    if sayac:
        en_cok = max(sayac, key=sayac.get)
        print(f"🔥 En çok satılan: {en_cok}")
    else:
        print("Henüz satış yok")

# Müşteri listesi
def musteri_listele():
    print("\n👥 Müşteriler:")
    for m in musteriler:
        print(m)

# Dosyaya kaydetme
def verileri_kaydet():
    data = {
        "stok": stok,
        "siparisler": siparisler,
        "musteriler": musteriler
    }

    with open("kafe_veri.json", "w") as f:
        json.dump(data, f)

    print("💾 Veriler kaydedildi")

# Dosyadan okuma
def verileri_yukle():
    try:
        with open("kafe_veri.json", "r") as f:
            data = json.load(f)
            print("📂 Veriler yüklendi")
            return data
    except:
        print("❌ Kayıt bulunamadı")

# -----------------------------
# MENÜ SİSTEMİ (DÖNGÜ)
# -----------------------------

while True:
    print("\n--- KAFE SİSTEMİ ---")
    print("1- Sipariş Ekle")
    print("2- Günlük Gelir")
    print("3- Stok Kontrol")
    print("4- Müşteri Listesi")
    print("5- En Çok Satılan Ürün")
    print("6- Kaydet")
    print("0- Çıkış")

    secim = input("Seçim: ")

    if secim == "1":
        musteri = input("Müşteri adı: ")
        urun = input("Ürün: ")
        adet = int(input("Adet: "))
        siparis_ekle(musteri, urun, adet)

    elif secim == "2":
        gunluk_gelir()

    elif secim == "3":
        stok_kontrol()

    elif secim == "4":
        musteri_listele()

    elif secim == "5":
        en_cok_satilan()

    elif secim == "6":
        verileri_kaydet()

    elif secim == "0":
        print("Çıkış yapılıyor...")
        break

    else:
        print("Geçersiz seçim!")
        