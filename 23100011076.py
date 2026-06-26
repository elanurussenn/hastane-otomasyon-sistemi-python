#ELANUR USŞEN 23100011076
toplam_hasta_sayısı=0
hasta_bilgisi={}
def hasta_kayit():
    global toplam_hasta_sayısı
    global hasta_bilgileri
    toplam_hasta_sayısı += 1
    hasta_bilgileri={}
    hasta_bilgileri["TC"]=int(input("⚝HASTANIN TC KIMLIK NUMARASINI GIRINIZ(11 RAKAM):"))
    hasta_bilgileri["AD-SOYAD"] =(input("⚝HASTANIN ADINI VE SOYADINI GIRINIZ:"))
    hasta_bilgileri["TELEFON"] = int(input("⚝HASTANIN TELEFON NUMARASINI GIRINIZ:"))
    hasta_bilgileri["DOGUM TARIHI"] =(input("⚝HASTANIN DOGUM TARIHINI ARADA '-' ISARETINI KULLANARAK GIRINIZ(G-A-Y):"))
    hasta_bilgileri["CİNSİYET"] = (input("⚝HASTANIN CİNSİYETİNİ GIRINIZ:"))
    hasta_bilgileri["YASADIGI YER"] = (input("⚝HASTANIN YASADIGI YERI GIRINIZ:"))
    d_gun,d_ay,d_yil=hasta_bilgileri["DOGUM TARIHI"].split("-")
    d_gun=int(d_gun)
    d_ay=int(d_ay)
    d_yil=int(d_yil)
    def yasHesapla(sozluk):
        fgun = sozluk["b_gun"] - sozluk["d_gun"]
        if fgun < 0:
            fgun += 30
            sozluk["b_ay"] -= 1
        fay = sozluk["b_ay"] - sozluk["d_ay"]
        if fay < 0:
            fay += 12
            sozluk["b_yil"] -= 1
        fyil = sozluk["b_yil"] - sozluk["d_yil"]
        return [fyil,fay,fgun]
    print("⚕️HASTANIN YASININ HESAPLANMASI ICIN LUTFEN ASAGIDA ISTENILEN VERILERI RAKAMLA GIRINIZ!")
    b_gun,b_ay,b_yil=(input("⚝BUGUNUN TARIHINI ARADA '-' ISARETINI KULLANARAK GIRINIZ(G-A-Y):")).split("-")
    b_yil = int(b_yil)
    b_ay = int(b_ay)
    b_gun = int(b_gun)
    sozluk = {
        "d_yil": d_yil,
        "d_ay": d_ay,
        "d_gun": d_gun,
        "b_yil": b_yil,
        "b_ay": b_ay,
        "b_gun": b_gun}
    hasta_bilgileri["YAŞI"]=yasHesapla(sozluk)
    hasta_bilgisi["TC"]=hasta_bilgileri
    with open("23100011076_hasta_bilgileri.txt", "a+") as dosya:
        dosya.seek(0)
        if dosya.read() == "":
            dosya.write(
                "{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}\n".format("TC", "AD-SOYAD", "TELEFON", "DOGUM TARIHI","CINSIYET", "YASADIGI YER", "HASTANIN YASI"))
        dosya.write(
            f"{hasta_bilgisi["TC"]['TC']:<20}{hasta_bilgisi["TC"]['AD-SOYAD']:<20}{hasta_bilgisi["TC"]['TELEFON']:<20}{hasta_bilgisi["TC"]['DOGUM TARIHI']:<20}{hasta_bilgisi["TC"]['CİNSİYET']:<20}{hasta_bilgisi["TC"]['YASADIGI YER']:<20}{hasta_bilgisi["TC"]['YAŞI'][0]}\n")

def hasta_listele():
    with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
         bilgiler=dosya.read()
         print(bilgiler)

def hasta_arama():
    aranan_tc=int(input("⚝LUTFEN ARADIGINIZ HASTANIN TC KIMLIK NUMARASINI GIRINIZ:"))
    tc_list=[]
    sayac=1
    j=1
    with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
         for satir in dosya:
             satir = satir.strip()
             if satir:
                 satir = satir[:11]
                 tc_list.append(satir)
         del tc_list[0]
         for tc in tc_list:
             sayac += 1
             if aranan_tc==int(tc):
                 print("⚕️ARANAN TC ILE UYUSAN HASTA KAYDI BULUNDU,BILGILER YAZDIRILIYOR...\n")
                 break
         else:
             print("⚠️ARANAN TC ILE UYUSAN HERHANGI BIR KAYIT BULUNAMADI,LUTFEN TC NUMARASINI 11 KARAKTERLI GIRMEYI UNUTMAYIN!")
             return
         print("{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}".format("TC", "AD-SOYAD", "TELEFON", "DOGUM TARIHI","CINSIYET", "YASADIGI YER", "HASTANIN YASI"))
         dosya.seek(0)
         for satir in dosya:
             j+=1
             if j==sayac+1:
                 print(satir)
                 break

def hasta_sil():
    aranan_tc = int(input("⚝LUTFEN ARADIGINIZ HASTANIN TC KIMLIK NUMARASINI GIRINIZ:"))
    tc_list = []
    sayac = 0
    with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
        for satir in dosya:
            satir = satir.strip()
            if satir:
                satir = satir[:11]
                tc_list.append(satir)
        del tc_list[0]
        for tc in tc_list:
            sayac += 1
            if aranan_tc == int(tc):
                print("⚕️ARANAN TC ILE UYUSAN HASTA KAYDI BULUNDU,BILGILER SİLİNİYOR...")
                break
        else:
            print(
                "⚠️ARANAN TC ILE UYUSAN HERHANGI BIR KAYIT BULUNAMADI,LUTFEN TC NUMARASINI 11 KARAKTERLI GIRMEYI UNUTMAYIN!")
            return
        dosya.seek(0)
        print(f"⚕️{aranan_tc} TC KIMLIK NUMARALI HASTA ILE ILGILI BİLGİLER SİLİNDİ")
        dos_liste=dosya.readlines()
        del dos_liste[sayac]
        with open("23100011076_hasta_bilgileri.txt", "w") as dosya:
            for satir in dos_liste:
                dosya.write(satir)


def hasta_guncelle():
    aranan_tc = int(input("⚝LUTFEN GUNCELLEME YAPMAK ISTEDIGINIZ HASTANIN TC KIMLIK NUMARASINI GIRINIZ:"))
    tc_list = []
    sayac = 0
    with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
        for satir in dosya:
            satir = satir.strip()
            if satir:
                satir = satir[:11]
                tc_list.append(satir)
        del tc_list[0]
        for tc in tc_list:
            sayac += 1
            if aranan_tc == int(tc):
                print("⚕️ARANAN TC ILE UYUSAN HASTA KAYDI BULUNDU,GUNCELLEME ISLEMI BASLAMAKTADIR...")
                break
        else:
            print(
                "⚠️ARANAN TC ILE UYUSAN HERHANGI BIR KAYIT BULUNAMADI,LUTFEN TC NUMARASINI 11 KARAKTERLI GIRMEYI UNUTMAYIN!")
            return
        dosya.seek(0)
        dos_liste = dosya.readlines()
    secim3 = int(input("⚕️LUTFEN GUNCELLEMEK ISTEDIGIIZ BILGININ YANINDAKI NUMARASINI GIRINIZ:"))
    if secim3==1:
       Ntc=(input("⚝HASTANIN YENİ TC KIMLIK NUMARASINI GIRINIZ(11 RAKAM):"))
       str="        "
       dos_liste[sayac] = Ntc +str+ dos_liste[sayac][19:]
       print("⚕️GUNCELLEME ISLEMI TAMAMLANDI!")
    elif secim3==2:
        ad_soyad = (input("⚝HASTANIN YENİ AD-SOYADINI GIRINIZ:"))
        uzunluk=len(ad_soyad)
        str=""
        for i in range(19-uzunluk):
            str+=" "
        dos_liste[sayac] =dos_liste[sayac][:20]+ ad_soyad + str + dos_liste[sayac][39:]
        print("⚕️GUNCELLEME ISLEMI TAMAMLANDI!")
    elif secim3==3:
        telefon = (input("⚝HASTANIN YENİ TELEFON NUMARASINI GIRINIZ:"))
        uzunluk = len(telefon)
        str = ""
        for i in range(19 - uzunluk):
            str += " "
        dos_liste[sayac] = dos_liste[sayac][:40] + telefon + str + dos_liste[sayac][59:]
        print("⚕️GUNCELLEME ISLEMI TAMAMLANDI!")
    elif secim3==4:
        dogum = (input("⚝HASTANIN YENİ DOGUM TARIHINI GIRINIZ:"))
        uzunluk = len(dogum)
        str = ""
        for i in range(19 - uzunluk):
            str += " "
        dos_liste[sayac] = dos_liste[sayac][:60] + dogum + str + dos_liste[sayac][79:]
        print("⚕️GUNCELLEME ISLEMI TAMAMLANDI!")
    elif secim3==5:
        cinsiyet = (input("⚝HASTANIN CİNSİYETİNİ GIRINIZ:"))
        uzunluk = len(cinsiyet)
        str = ""
        for i in range(19 - uzunluk):
            str += " "
        dos_liste[sayac] = dos_liste[sayac][:80] + cinsiyet + str + dos_liste[sayac][99:]
        print("⚕️GUNCELLEME ISLEMI TAMAMLANDI!")
    elif secim3==6:
        yer = (input("⚝HASTANIN YENİ YASADIGI YERI GIRINIZ:"))
        uzunluk = len(yer)
        str = ""
        for i in range(19 - uzunluk):
            str += " "
        dos_liste[sayac] = dos_liste[sayac][:100] + yer + str + dos_liste[sayac][119:]
        print("⚕️GUNCELLEME ISLEMI TAMAMLANDI!")
    elif secim3==7:
        yas = (input("⚝HASTANIN YASINI GIRINIZ:"))
        uzunluk = len(yas)
        str = ""
        for i in range(19 - uzunluk):
            str += " "
        dos_liste[sayac] = dos_liste[sayac][:120] + yas + str + dos_liste[sayac][139:]+"\n"
        print("⚕️GUNCELLEME ISLEMI TAMAMLANDI!")
    else:
        print("⚠️HATALI NUMARA GIRISINDE BULUNDUNUZ,LUTFEN GIRDIGINIZ NUMARAYI KONTROL EDIN!")
    with open("23100011076_hasta_bilgileri.txt", "w") as dosya:
        for satir in dos_liste:
            dosya.write(satir)


def nakil_hastalar_listele():
     print("\n")
     with open("23100011076_nakil_hasta_bilgileri.txt", "r+") as dosya:
          bilgiler = dosya.read()
          print(bilgiler)


nakil_hasta_bilgileri = {}
def hasta_nakil():
    aranan_tc = int(input("⚝LUTFEN NAKIL YAPMAK ISTEDIGINIZ HASTANIN TC KIMLIK NUMARASINI GIRINIZ:"))
    nakil_tarihi = input("⚝LUTFEN NAKIL TARIHINI GIRINIZ (G-A-Y):")
    nakil_yeri = input("⚝LUTFEN NAKIL EDILDIGI YERI GIRINIZ:")
    tc_list = []
    sayac = 0
    with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
        for satir in dosya:
            satir = satir.strip()
            if satir:
                satir = satir[:11]
                tc_list.append(satir)
        del tc_list[0]
        for tc in tc_list:
            sayac += 1
            if aranan_tc == int(tc):
                print("⚕️ARANAN TC ILE UYUSAN HASTA KAYDI BULUNDU, NAKIL ISLEMI BASLAMAKTADIR...")
                break
        else:
            print(
                "⚠️ARANAN TC ILE UYUSAN HERHANGI BIR KAYIT BULUNAMADI, LUTFEN TC NUMARASINI 11 KARAKTERLI GIRMEYI UNUTMAYIN!")
            return
    nakil_bilgisi = {
        "TC": aranan_tc,
        "NAKIL TARIHI": nakil_tarihi,
        "NAKIL YERI": nakil_yeri
    }
    nakil_hasta_bilgileri[aranan_tc] = nakil_bilgisi
    with open("23100011076_nakil_hasta_bilgileri.txt", "a+") as dosya:
        dosya.seek(0)
        if dosya.read() == "":
            dosya.write("{:<20}{:<20}{:<20}\n".format("TC", "NAKIL TARIHI", "NAKIL YERI"))
        dosya.write("{:<20}{:<20}{:<20}\n".format(nakil_bilgisi["TC"], nakil_bilgisi["NAKIL TARIHI"],nakil_bilgisi["NAKIL YERI"]))
    print("⚕️HASTA NAKIL TALEBINDE BULUNULDU!")
    with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
        dosya.seek(0)
        dos_liste = dosya.readlines()
        del dos_liste[sayac]
        with open("23100011076_hasta_bilgileri.txt", "w") as dosya:
            for satir in dos_liste:
                dosya.write(satir)

def ilac_arama():
    print("""  
   1111111     --      PAROL
   1111112     --      PAROL PLUS
   1111233     --      DEXFORTE
   1455768     --      CALPOL
   1788908     --      NEXIUM
   0000000     --      MAJEZİK
   6666666     --      ALVERES
   1239066     --      İBRAMİNAL-COLD
   2222222     --      COLD
   6767676     --      THERAFLU\n""")
    aranan_barkod = int(input("⚝LUTFEN ARADIGINIZ ILACIN BARKOD NUMARASINI GIRINIZ:"))
    barkod_list = []
    sayac = 0
    j=1
    with open("23100011076_ilaclar.txt", "r+") as dosya:
        for satir in dosya:
            satir = satir[:8]
            barkod_list.append(satir)
        del barkod_list[0]
        for barkod in barkod_list:
            sayac += 1
            if aranan_barkod == int(barkod):
                print("⚕️ARANAN BARKOD ILE UYUSAN İLAC KAYDI BULUNDU!")
                break
        else:
            print(
                "⚠️ARANAN BARKOD ILE UYUSAN HERHANGI BIR KAYIT BULUNAMADI!")
            return
        print("\n")
        print(
            "{:<20}{:<20}{:<20}{:<20}".format("BARKOD NUMARASI","STOK SAYISI","UCRET","ILAC ADI"))
        dosya.seek(0)
        for satir in dosya:
            j += 1
            if j == sayac + 2:
                print(satir)
                break

def nobetcı_ecz():
    print("\n⚝-------------------⚕️3 HAFTALIK NOBETCI ECZANELER⚕️---------------------------------------------⚝\n")
    with open("23100011076_ilaclar.txt", "r") as dosya:
        satirlar = dosya.readlines()
    istenen_satirlar = satirlar[14:26]
    for satir in istenen_satirlar:
        print(satir, end="")

def hesapla():
    secim2 = input("⚕️LUTFEN YAPMAK ISTEDIGINIZ ISLEMIN HARFINI GIRINIZ:")
    if secim2 == "a" or secim2 == "A":
        print("\n-----BEDEN KITLE ENDEKSI HESAPLAMA-----")
        kilo = int(input("⚕️KİLONUZU KG CİNSİNDEN GİRİNİZ:"))
        boy = int(input("⚕️BOYUNUZU CM CINSINDEN GİRİNİZ:"))

        def vke_hesapla(boy, kilo):
            boy /= 100
            vke = kilo / (boy ** 2)
            vke = round(vke, 2)
            print("\n****⚝SONUC⚝****")
            if vke <= 18.5:
                print("KATEGORİ=ZAYIF      OBEZİTE SINIFI=---")
            elif 18.5 < vke <= 24.9:
                print("KATEGORİ=NORMAL     OBEZİTE SINIFI=---")
            elif 24.9 < vke <= 29.9:
                print("KATEGORİ=KİLOLU      OBEZİTE SINIFI=---")
            elif 29.9 < vke <= 34.9:
                print("KATEGORİ=ŞİŞMAN      OBEZİTE SINIFI=1")
            elif 34.9 < vke <= 39.9:
                print("KATEGORİ=AŞIRI ŞİŞMAN      OBEZİTE SINIFI=2")
            elif 39.9 < vke:
                print("KATEGORİ=YUKSEK SEVIYELI ŞİŞMAANLIK     OBEZİTE SINIFI=3")

        vke_hesapla(boy, kilo)
    elif secim2 == "b" or secim2 == "B":
        print("\n-----TANSIYON UYGUNLUK KONTROLU-----")
        buyuktans = int(input("⚕️LUTFEN BUYUK TANSIYONUNUZU GIRINIZ:"))
        kucuktans = int(input("⚕️LUTFEN KUCUK TANSIYONUNUZU GIRINIZ:"))
        print("\n****⚝SONUC⚝****")
        def tansıyon_uygunluk(buyuktans, kucuktans):
            if buyuktans >= 160 and kucuktans >= 100:
                print("COK YUKSEK TANSIYONA SAHIPSINIZ")
            elif 140 <= buyuktans < 160 and 90 <= kucuktans < 100:
                print("YUKSEK TANSIYONA SAHIPSINIZ")
            elif 120 <= buyuktans < 140 and 80 <= kucuktans < 90:
                print("SAGLIKLI BIR TANSIYONA SAHIPSINIZ")
            elif 90 <= buyuktans < 120 and 60 <= kucuktans < 80:
                print("EN İDEAL TANSIYONA SAHIPSINIZ")
            elif 90 > buyuktans and 60 > kucuktans:
                print("DUSUK TANSIYONA SAHIPSINIZ")
            else:
                print("TANSIYONUNUZDA PROBLEM VAR EN KISA SUREDE ILACLARINIZI ALIN")
        tansıyon_uygunluk(buyuktans, kucuktans)
    elif secim2 == "c" or secim2 == "C":
        print("⚕️YASAM SURESI HESAPLAMA SADECE KAYITLI OLAN HASTALARIMIZDA YAPILABILMEKTEDIR!")
        aranan_tc = int(input("⚝LUTFEN HASTANIN TC KIMLIK NUMARASINI GIRINIZ:"))
        tc_list = []
        sayac = 1
        j = 1
        with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
            for satir in dosya:
                satir = satir.strip()
                if satir:
                    satir = satir[:11]
                    tc_list.append(satir)
            del tc_list[0]
            for tc in tc_list:
                sayac += 1
                if aranan_tc == int(tc):
                    print("⚕️ARANAN TC ILE UYUSAN HASTA KAYDI BULUNDU,BILGILER YAZDIRILIYOR...")
                    break
            else:
                print(
                    "⚠️ARANAN TC ILE UYUSAN HERHANGI BIR KAYIT BULUNAMADI!")
                return

            dosya.seek(0)
            for satir in dosya:
                j += 1
                if j == sayac + 1:
                    tarih=(satir[60:71])
                    break
        d_gun = int(tarih[0:2])
        d_ay = int(tarih[3:5])
        d_yil = int(tarih[6:10])
        def yasHesapla(sozluk):
            fgun = sozluk["b_gun"] - sozluk["d_gun"]
            if fgun < 0:
                fgun += 30
                sozluk["b_ay"] -= 1
            fay = sozluk["b_ay"] - sozluk["d_ay"]
            if fay < 0:
                fay += 12
                sozluk["b_yil"] -= 1
            fyil = sozluk["b_yil"] - sozluk["d_yil"]
            print("\n******⚝SONUC⚝******")
            print(f"⚝{fyil} YİL {fay} AY VE {fgun} GUN YASADINIZ!")
        print("⚕️HASTANIN YASININ HESAPLANMASI ICIN LUTFEN ASAGIDA ISTENILEN VERILERI RAKAMLA GIRINIZ!")
        b_gun, b_ay, b_yil = (input("⚝BUGUNUN TARIHINI ARADA '-' ISARETINI KULLANARAK GIRINIZ(G-A-Y):")).split("-")
        b_yil = int(b_yil)
        b_ay = int(b_ay)
        b_gun = int(b_gun)
        sozluk = {
            "d_yil": d_yil,
            "d_ay": d_ay,
            "d_gun": d_gun,
            "b_yil": b_yil,
            "b_ay": b_ay,
            "b_gun": b_gun}
        yasHesapla(sozluk)
    elif secim2 == "d" or secim2 == "D":
        def met_hızhesapla():
            yas=float(input("⚝LUTFEN YASINIZI GIRIN:"))
            kilo=float(input("⚝LUTFEN KİLONUZU GİRİN KG CİNSİNDEN:"))
            boy=float(input("⚝LUTFEN BOYUNUZU GİRİN CM CİNSİNDEN:"))
            hız=655.1+(9.56*kilo)+(1.85*boy)-(4.68*yas)
            hız=round(hız,2)
            print("\n*******⚝SONUC⚝*******")
            print(f"BAZAL METABOLIZMA HIZINIZ--> {hız} kcal/gün")
        met_hızhesapla()
    else:
        print("⚠️HATALI HARF GIRISINDE BULUNDUNUZ,LUTFEN GIRDIGINIZ HARFI KONTROL EDIN!")

def test_giris():
    print("""             1-HAMİLELİK TESTİ SONUCU GİRİSİ
             2-KAN GRUBU TESİ SONUCU GİRİSİ
             3-COVID-19 TESTİ SONUCU GİRİSİ""")
    secim0=int(input("⚕️LUTFEN GIRISINI YAPMAK İSTEDİGİNİZ İSLEMİN YANINDAKI NUMARAYI GIRINIZ: "))
    aranan_tc = int(input("⚝LUTFEN BILGI GIRISI YAPACAGINIZ HASTANIN TC KIMLIK NUMARASINI GIRINIZ:"))
    tc_list = []
    sayac = 1
    j = 1
    with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
        for satir in dosya:
            satir = satir.strip()
            if satir:
                satir = satir[:11]
                tc_list.append(satir)
        del tc_list[0]
        for tc in tc_list:
            sayac += 1
            if aranan_tc == int(tc):
                print("⚕️ARANAN TC ILE UYUSAN HASTA KAYDI BULUNDU,BEKLEYINIZ...\n")
                break
        else:
            print(
                "⚠️ARANAN TC ILE UYUSAN HERHANGI BIR KAYIT BULUNAMADI,LUTFEN TC NUMARASINI 11 KARAKTERLI GIRMEYI UNUTMAYIN!")
            return
    if secim0==1:
        with open("23100011076_ilaclar.txt", "a") as f:
            with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
                dosya.seek(0)
                for satir in dosya:
                    j += 1
                    if j == sayac + 1:
                        f.write(
                            "{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}\n".format("TC", "AD-SOYAD", "TELEFON","DOGUM TARIHI", "CINSIYET","YASADIGI YER", "HASTANIN YASI"))
                        f.write(satir)
                        hamile_mi=input("⚝HASTA HAMILELIK TESTI SONUCU POZITIFSE + NEGATIFSE - GIRINIZ:")
                        f.write("\nYUKARDIDA BILGISI VERILEN HASTAYA AIT YAPILAN TESTIN SONUC GIRISI ASAGIDAKI GIBIDIR...\nHAMILELIK TESTI SONUCUNUZ---> {}".format(hamile_mi))
                        f.write("\n\n\n")
                        print("⚕️TEST SONUCU GIRISI BASARIYLA GERCEKLESTI!")
                        return
    elif secim0==2:
        with open("23100011076_ilaclar.txt", "a") as f:
            with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
                dosya.seek(0)
                for satir in dosya:
                    j += 1
                    if j == sayac + 1:
                        f.write(
                            "{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}\n".format("TC", "AD-SOYAD", "TELEFON","DOGUM TARIHI", "CINSIYET","YASADIGI YER", "HASTANIN YASI"))
                        f.write(satir)
                        print("""                                 1=OO(-)              2=A0(-)  
                                 3=AA(-)              4=BB(-)
                                 5=AB(-)              6=B0(-)
                                 7=BB(+)              8=00(+)
                                 9=AO(+)              10=AA(+)
                                 11=AB(+)             12=B0(+)""")
                        kangrubunum=int(input("⚝HASTA KAN GRUBU TESTI SONUCUNU YUKARIDAKILERDEN HANGISIYSE GIRINIZ:"))
                        kangrubu=""
                        if kangrubunum==1:
                            kangrubu="OO(-)"
                        elif kangrubunum==2:
                            kangrubu="A0(-)"
                        elif kangrubunum==3:
                            kangrubu="AA(-)"
                        elif kangrubunum==4:
                            kangrubu="BB(-)"
                        elif kangrubunum==5:
                            kangrubu="AB(-)"
                        elif kangrubunum==6:
                            kangrubu="B0(-)"
                        elif kangrubunum==7:
                            kangrubu="BB(+)"
                        elif kangrubunum==8:
                            kangrubu="00(+)"
                        elif kangrubunum==9:
                            kangrubu="AO(+)"
                        elif kangrubunum==10:
                            kangrubu="AA(+)"
                        elif kangrubunum==11:
                            kangrubu="AB(+)"
                        elif kangrubunum==12:
                            kangrubu="B0(+)"
                        f.write("\nYUKARDIDA BILGISI VERILEN HASTAYA AIT YAPILAN TESTIN SONUC GIRISI ASAGIDAKI GIBIDIR...\nKAN GRUBU TESTI SONUCUNUZ--->{}".format(kangrubu))
                        f.write("\n\n\n")
                        print("⚕️TEST SONUCU GIRISI BASARIYLA GERCEKLESTI!")
                        return

    elif secim0==3:
        with open("23100011076_ilaclar.txt", "a") as f:
            with open("23100011076_hasta_bilgileri.txt", "r+") as dosya:
                dosya.seek(0)
                for satir in dosya:
                    j += 1
                    if j == sayac + 1:
                        f.write(
                            "{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}\n".format("TC", "AD-SOYAD", "TELEFON","DOGUM TARIHI", "CINSIYET","YASADIGI YER", "HASTANIN YASI"))
                        f.write(satir)
                        vırusmu=input("⚝HASTA COVID-19 TESTI SONUCU POZITIFSE + NEGATIFSE - GIRINIZ:")
                        f.write("\nYUKARDIDA BILGISI VERILEN HASTAYA AIT YAPILAN TESTIN SONUC GIRISI ASAGIDAKI GIBIDIR...\nCOVID-19 TESTI SONUCUNUZ---> {}".format(vırusmu))
                        f.write("\n\n\n")
                        print("⚕️TEST SONUCU GIRISI BASARIYLA GERCEKLESTI!")
                        return
    else:
        print("⚠️HATALI NUMARA GIRISINDE BULUNDUNUZ,LUTFEN GIRDIGINIZ HARFI KONTROL EDIN!")


def test_hayıtlarınınhepsi():
    print("\n⚝-------------------⚕️YAPILAN TUM TEST ISLEMLERININ KAYITLARI⚕️---------------------------------------------⚝\n")
    with open("23100011076_ilaclar.txt", "r") as dosya:
        satirlar = dosya.readlines()
    istenen_satirlar = satirlar[53:]
    for satir in istenen_satirlar:
        print(satir, end="")


def doktormesai():
    print("\n⚝--------------------------------⚕️DOKTORLARIN CALISMA GUNLERI VE SAATLERİ⚕️---------------------------------------------⚝\n")
    with open("23100011076_ilaclar.txt", "r") as dosya:
        satirlar = dosya.readlines()
    istenen_satirlar = satirlar[28:49]
    for satir in istenen_satirlar:
        print(satir, end="")

def randevu_al():
    try:
        tc = int(input("⚝TC KIMLIK NUMARANIZI GIRINIZ:"))
        ad = (input("⚝ ADINIZ VE SOYADINIZI GIRINIZ:"))
        tel = int(input("⚝ TELEFON NUMARANIZI GIRINIZ:"))
        dogum = (input("⚝ DOGUM TARIHINIZI ARADA '-' ISARETINI KULLANARAK GIRINIZ(G-A-Y):"))
        cins = (input("⚝CINSIYETİNIZI GIRINIZ:"))
        yer = (input("⚝YASADIGINIZ YERI GIRINIZ:"))
        doktormesai()
        print("⚕️LUTFEN RANDEVU ALMAK ISTEDIGINIZ DOKTORUN CALISMA GUN VE SAATLERINE DIKKAT EDEREK RANDEVU KAYDI OLUSTURUNUZ!")
        doktor = input("⚝HANGI DOKTORDAN RANDEVU ALMAK ISTERSINIZ:")
        saat = input("⚝HANGI SAAT ICIN ALMAK ISTERSINIZ RANDEVUNUZU(ARADA NOKTA OLACAK SEKILDE GIRINIZ):")
        with open("23100011076_randevu.txt", "a+") as dosya:
             dosya.seek(0)
             if dosya.read() == "":
                dosya.write( "{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}{:<20}\n".format("TC", "AD-SOYAD", "TELEFON", "DOGUM TARIHI","CINSIYET", "YASADIGI YER", "SECILEN DOKTOR", "RAND.SAATI"))
             dosya.write(f"{tc:<20}{ad:<20}{tel:<20}{dogum:<20}{cins:<20}{yer:<20}{doktor:<20}{saat:<20}\n")
        print("⚕️RANDEVU KAYDINIZI TAMAMLAMIS BULUNMAKTASINIZ!")
    except:
        print("HATALI BILGI GIRISI")

print("\n=============================⚕️HASTANE OTOMASYONUNA HOSGELDINIZ⚕️==================================\n\n")
def menu():
    while True:
        print("\n☆-------------------------------------------------------------------------------------------------☆\n")
        print("""                           1-HASTA İLE İLGİLİ İŞLEMLER
                              A)HASTA KAYIT İŞLEMİ
                              B)HASTA BİLGİ GÜNCELLEME İŞLEMİ
                              ↪ 1)TC    2)AD-SOYAD    3)TELEFON    4)DOGUM TARIHI    5)CINSIYET    6)YASADIGI YER    7)YAS
                              C)HASTA ARAMA
                              D)HASTA SİLME
                              E)HASTALARI LİSTELE
                              F)HASTA NAKIL ETME TALEBI ISTE
                              G)NAKIL EDILEN HASTALARI GORUNTULE

                           2-İLACLAR İLE İLGİLİ İŞLEMLER
                              A)İLAC ARAMA

                           3-RANDEVU ALMA İLE İLGİLİ İŞLEMLER
                              A)RANDEVU ALMA
                              B)DOKTOR ÇALIŞMA SAATLERİ/GUNLERI GORUNTULE

                           4-LABORATUVAR TEST SONUCLARI İLE İLGİLİ İŞLEMLER 
                              A)TEST SONUCUNUN GİRİŞİNİ YAP
                              B)TUM TEST KAYITLARINI GORUNTULE

                           5-HASTA VERILERI ILE ILGILI HESAPLAMALAR
                              A)BEDEN KITLE ENDEKSI HESAPLAMA
                              B)TANSIYON UYGUNLUK KONTROLU
                              C)YASAM SURESI HESAPLAMA
                              D)BAZAL METABOLIZMA HIZI HESAPLAMA

                           6-DIGER ISLEMLER
                              A)NOBETCI ECZANELERI GORUNTULE
                              B)CIKIS  
                  """)
        print("☆-------------------------------------------------------------------------------------------------☆")
        try:
            secim = int(input("\n⚕️LUTFEN YAPMAK ISTEDIGINIZ ISLEMIN BOLUM NUMARASINI GIRINIZ:"))
            if secim == 6:
                secim2 = input("⚕️LUTFEN YAPMAK ISTEDIGINIZ ISLEMIN HARFINI GIRINIZ:")
                if secim2 == "B" or secim2 == "b":
                    print("⚝CIKIS ISLEMINIZ GERCEKLESTIRILIYOR...\n⚝CIKIS ISLEMI BASARIYLA GERCEKLESTIRILDI!")
                    break
                elif secim2 == "a" or secim2 == "A":
                    nobetcı_ecz()
                else:
                    print("⚠️HATALI HARF GIRISINDE BULUNDUNUZ,LUTFEN GIRDIGINIZ HARFI KONTROL EDIN!")
            elif secim == 5:
                hesapla()
            elif secim == 4:
                secim2 = input("⚕️LUTFEN YAPMAK ISTEDIGINIZ ISLEMIN HARFINI GIRINIZ:")
                if secim2 == "a" or secim2 == "A":
                    test_giris()
                elif secim2 == "b" or secim2 == "B":
                    test_hayıtlarınınhepsi()
                else:
                    print("⚠️HATALI HARF GIRISINDE BULUNDUNUZ,LUTFEN GIRDIGINIZ HARFI KONTROL EDIN!")
            elif secim == 3:
                secim2 = input("⚕️LUTFEN YAPMAK ISTEDIGINIZ ISLEMIN HARFINI GIRINIZ:")
                if secim2 == "a" or secim2 == "A":
                    randevu_al()
                elif secim2 == "b" or secim2 == "B":
                    doktormesai()
                else:
                    print("⚠️HATALI HARF GIRISINDE BULUNDUNUZ,LUTFEN GIRDIGINIZ HARFI KONTROL EDIN!")
            elif secim == 2:
                secim2 = input("⚕️LUTFEN YAPMAK ISTEDIGINIZ ISLEMIN HARFINI GIRINIZ:")
                if secim2 == "a" or secim2 == "A":
                    ilac_arama()
                else:
                    print("⚠️HATALI HARF GIRISINDE BULUNDUNUZ,LUTFEN GIRDIGINIZ HARFI KONTROL EDIN!")
            elif secim == 1:
                secim2 = input("⚕️LUTFEN YAPMAK ISTEDIGINIZ ISLEMIN HARFINI GIRINIZ:")
                if secim2 == "a" or secim2 == "A":
                    hasta_kayit()
                elif secim2 == "b" or secim2 == "B":
                    hasta_guncelle()
                elif secim2 == "c" or secim2 == "C":
                    hasta_arama()
                elif secim2 == "d" or secim2 == "D":
                    hasta_sil()
                elif secim2 == "e" or secim2 == "E":
                    hasta_listele()
                elif secim2 == "f" or secim2 == "F":
                    hasta_nakil()
                elif secim2 == "g" or secim2 == "G":
                    nakil_hastalar_listele()
                else:
                    print("⚠️HATALI HARF GIRISINDE BULUNDUNUZ,LUTFEN GIRDIGINIZ HARFI KONTROL EDIN!")
            else:
                print("⚠️HATALI NUMARA GIRISINDE BULUNDUNUZ,LUTFEN GIRDIGINIZ NUMARAYI KONTROL EDIN!")
        except:
            print("LUTFEN GECERLI BIR SAYI GIRINIZ!")

menu()
#son