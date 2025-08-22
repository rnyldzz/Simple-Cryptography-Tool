def sezar_sifrele(metin, anahtar):
    """
    Girilen metni Sezar şifrelemesi ile şifreler.
    """
    sonuc = ""
    for karakter in metin:
        if karakter.isalpha():
            if karakter.isupper():
                yeni_ascii = (ord(karakter) - 65 + anahtar) % 26 + 65
                sonuc += chr(yeni_ascii)
            else:
                yeni_ascii = (ord(karakter) - 97 + anahtar) % 26 + 97
                sonuc += chr(yeni_ascii)
        else:
            sonuc += karakter
    return sonuc

def sezar_coz(metin, anahtar):
    """
    Şifrelenmiş metni Sezar şifrelemesi ile çözer.
    """
    return sezar_sifrele(metin, -anahtar)

# Kullanıcıdan giriş alma
print("Şifrelenecek metni girin:")
giris_metni = input()

print("Şifreleme anahtarını (sayı) girin:")
sifreleme_anahtari = int(input())

# Metni şifreleme
sifreli_metin = sezar_sifrele(giris_metni, sifreleme_anahtari)
print(f"Şifrelenmiş Metin: {sifreli_metin}")

# Metni çözme
cozulmus_metin = sezar_coz(sifreli_metin, sifreleme_anahtari)
print(f"Çözülmüş Metin: {cozulmus_metin}")
