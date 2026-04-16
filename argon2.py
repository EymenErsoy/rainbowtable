import os
import json
import time
from tqdm import tqdm

def salt_listesi_olustur_ve_kaydet(boyut, adet, dosya_konumu):
    """
    Rastgele salt değerleri listesi oluşturur ve JSON formatında dosyaya kaydeder.
    Aynı salt değerinin oluşmasını engeller.

    Args:
        boyut: Salt değerinin boyutu (bayt cinsinden).
        adet: Oluşturulacak salt değeri adedi.
        dosya_konumu: Dosyanın kaydedileceği konum.
    """

    salt_kumesi = set()
    toplam_salt_sayisi = 0
    dosya_sayisi = 1
    baslangic_zamani = time.time()

    with tqdm(total=adet, desc=f"Salt ({boyut} bayt) oluşturuluyor", unit="salt") as pbar:
        while toplam_salt_sayisi < adet:
            dosya_adi = f"salt_{boyut}_bayt_{dosya_sayisi}.json"
            tam_dosya_yolu = os.path.join(dosya_konumu, dosya_adi)

            with open(tam_dosya_yolu, "w") as dosya:
                dosya.write("[\n")

                for i in range(20000000):
                    if toplam_salt_sayisi >= adet:
                        break

                    while True:
                        salt = os.urandom(boyut)
                        salt_hex = salt.hex()
                        if salt_hex not in salt_kumesi:
                            salt_kumesi.add(salt_hex)
                            break

                    json.dump(salt_hex, dosya)
                    if i < 19999999 and toplam_salt_sayisi < adet - 1:
                        dosya.write(",\n")
                    else:
                        dosya.write("\n")

                    toplam_salt_sayisi += 1
                    pbar.update(1)

                    if (toplam_salt_sayisi) % 10000 == 0:
                        bitis_zamani = time.time()
                        gecen_sure = bitis_zamani - baslangic_zamani
                        hiz = 10000 / gecen_sure
                        pbar.set_description(f"Salt ({boyut} bayt) oluşturuluyor (Hız: {hiz:.2f} salt/s)")
                        baslangic_zamani = time.time()

                dosya.write("]\n")

            print(f"{tam_dosya_yolu} dosyasına {20000000} adet benzersiz salt değeri kaydedildi.")
            dosya_sayisi += 1

# Farklı boyutlarda salt listeleri oluştur ve kaydet
boyutlar = [52]
adet = 1000000000  # 100 milyon salt değeri

# Dosyaların kaydedileceği konum
dosya_konumu = r"x/argon_hash_dosyaları/salt_dosyalari"

# Klasör yoksa oluştur
if not os.path.exists(dosya_konumu):
    os.makedirs(dosya_konumu)

for boyut in boyutlar:
    salt_listesi_olustur_ve_kaydet(boyut, adet, dosya_konumu)

print("İşlem tamamlandı.")