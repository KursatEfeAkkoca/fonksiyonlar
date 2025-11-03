def deneme(yazı):
    print(yazı)
#isim=input("isminizi giriniz")
#deneme(isim)
def usbul(taban,us):
    global sonuc
    sonuc=taban**us
    return sonuc
taban=int(input("taban sayısını giriniz"))
us=int(input("üs sayısını giriniz"))
usbul(taban,us)
print(f"{taban}nin{us}kuvveti{sonuc}dir")