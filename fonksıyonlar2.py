def topla(sayi1,sayi2):
    global sonuc
    sonuc=sayi1+sayi2
    return sonuc

def carp(sayi1,sayi2):
    global sonuc
    sonuc=sayi1*sayi2
    return sonuc

def cikar(sayi1,sayi2):
    global sonuc
    sonuc=sayi1-sayi2
    return sonuc

def bol(sayi1,sayi2):
    global sonuc
    sonuc=sayi1/sayi2
    return sonuc
sayi1=float(input("istediğiniz ilk sayıyı giriniz"))
sayi2=float(input("istediğiniz diğer sayıyı giriiz"))
islem=input(""""
YAPMAK İSTEDİĞİNİZ İŞLEMİ SEÇİNİZ
1-TOPLAMA
2-ÇARPMA
3-ÇIKARMA
4-BOLME""")

if islem=="1":
    topla(sayi1,sayi2)
    print(sonuc)
elif islem=="3":
    cikar(sayi1,sayi2)
    print(sonuc)
elif islem=="2":
    carp(sayi1,sayi2)
    print(sonuc)
else:
    bol(sayi1,sayi2)
    print(sonuc)