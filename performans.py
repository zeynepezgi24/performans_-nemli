print("AKILLI ULAŞIM KARAR SİSTEMİ")

mesafe = float(input("Gideceğiniz mesafeyi km olarak giriniz: "))

acil = int(input("Acil mi? (1=Evet, 2=Hayır): "))

butce = int(input("Bütçeniz nedir? (1=Düşük, 2=Orta, 3=Yüksek): "))

if mesafe <= 1 and acil == 2:
    print("Önerilen ulaşım aracı: Yürüme")

elif butce == 1:
    print("Önerilen ulaşım aracı: Otobüs")

elif butce == 3 and mesafe >= 5 and acil == 2:
    print("Önerilen ulaşım aracı: Taksi")

elif acil == 1:
    print("Önerilen ulaşım aracı: Metro")

else:
    print("Önerilen ulaşım aracı: Otobüs")