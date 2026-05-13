import os

print("=== Dosya Uzantisi Dogrulayici ===")

girdi = input("Izin verilen uzantilari virgulle yazin (ornek: txt,pdf,jpg): ")
izinli_uzantilar = girdi.split(",")

temiz_liste = []
for u in izinli_uzantilar:
    u = u.strip().lower()
    if u.startswith("."):
        u = u[1:]
    if u != "":
        temiz_liste.append(u)

print("Izinli uzantilar:", temiz_liste)

while True:
    dosya_yolu = input("\nDosya yolu girin (cikmak icin q): ")

    if dosya_yolu == "q":
        print("Program sonlandi.")
        break

    if os.path.exists(dosya_yolu) == False:
        print("Hata: Dosya bulunamadi!")
        continue

    if os.path.isfile(dosya_yolu) == False:
        print("Hata: Bu bir dosya degil!")
        continue

    dosya_adi = os.path.basename(dosya_yolu)
    parcalar = dosya_adi.split(".")

    if len(parcalar) < 2 or parcalar[-1] == "":
        print("REDDEDILDI: Dosyanin uzantisi yok.")
        continue

    uzanti = parcalar[-1].lower()

    if uzanti in temiz_liste:
        print("KABUL: ." + uzanti + " uzantisi izinli.")
    else:
        print("REDDEDILDI: ." + uzanti + " uzantisi izinli degil.")