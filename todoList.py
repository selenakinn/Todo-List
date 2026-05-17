# Görevleri tutacak liste
gorevler = []

DOSYA_ADI = "gorevler.txt"


# Dosyadan görevleri yükleme
def gorevleri_yukle():
    global gorevler

    try:
        with open(DOSYA_ADI, "r", encoding="utf-8") as dosya:
            gorevler = [satir.strip() for satir in dosya.readlines()]

        print("Görevler başarıyla yüklendi.")

    except FileNotFoundError:
        print("Görev dosyası bulunamadı. Yeni liste oluşturuldu.")

    except Exception as hata:
        print("Dosya okunurken hata oluştu:", hata)


# Görevleri dosyaya kaydetme
def gorevleri_kaydet():
    try:
        with open(DOSYA_ADI, "w", encoding="utf-8") as dosya:
            for gorev in gorevler:
                dosya.write(gorev + "\n")

        print("Görevler başarıyla kaydedildi.")

    except Exception as hata:
        print("Dosya kaydedilirken hata oluştu:", hata)


# Görevleri listeleme
def gorevleri_listele():
    if len(gorevler) == 0:
        print("Henüz görev bulunmamaktadır.")
    else:
        print("\n--- GÖREV LİSTESİ ---")

        for i, gorev in enumerate(gorevler, start=1):
            print(f"{i}. {gorev}")

        print("----------------------")


# Yeni görev ekleme
def gorev_ekle():
    yeni_gorev = input("Yeni görev: ").strip()

    if yeni_gorev == "":
        print("Boş görev eklenemez!")
        return

    gorevler.append(yeni_gorev)

    print(f"'{yeni_gorev}' görevi eklendi.")

    gorevleri_kaydet()


# Görev düzenleme
def gorev_duzenle():
    gorevleri_listele()

    if len(gorevler) == 0:
        return

    try:
        numara = int(input("Düzenlemek istediğiniz görev numarası: "))

        if numara < 1 or numara > len(gorevler):
            print("Geçersiz görev numarası!")
            return

        yeni_metin = input("Yeni görev metni: ").strip()

        if yeni_metin == "":
            print("Boş görev girilemez!")
            return

        gorevler[numara - 1] = yeni_metin

        print("Görev başarıyla güncellendi.")

        gorevleri_kaydet()

    except ValueError:
        print("Lütfen bir sayı girin!")


# Görev silme
def gorev_sil():
    gorevleri_listele()

    if len(gorevler) == 0:
        return

    try:
        numara = int(input("Silmek istediğiniz görev numarası: "))

        if numara < 1 or numara > len(gorevler):
            print("Geçersiz görev numarası!")
            return

        silinen = gorevler.pop(numara - 1)

        print(f"'{silinen}' görevi silindi.")

        gorevleri_kaydet()

    except ValueError:
        print("Lütfen bir sayı girin!")


# Ana menü
def menu():
    gorevleri_yukle()

    while True:
        print("\n--- TO-DO LIST UYGULAMASI ---")
        print("1. Görevleri Listele")
        print("2. Yeni Görev Ekle")
        print("3. Görev Düzenle")
        print("4. Görev Sil")
        print("5. Çıkış")

        secim = input("Seçiminiz (1-5): ")

        if secim == "1":
            gorevleri_listele()

        elif secim == "2":
            gorev_ekle()

        elif secim == "3":
            gorev_duzenle()

        elif secim == "4":
            gorev_sil()

        elif secim == "5":
            print("Programdan çıkılıyor...")
            break

        else:
            print("Geçersiz seçim yaptınız!")


# Programı başlat
menu()