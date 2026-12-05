# -*- coding: utf-8 -*-
"""Ankara Hurdacı — site verisi. Teyitli (müşteri mesajı 2026-12-03): firma adı Ankara Hurdacı,
Yiğit Öztürk & Oruç Öztürk, 0545 871 05 91 (tek numara, 2026-12-04), ilçeler: Çankaya, Yenimahalle, Keçiören,
Çubuk, Pursaklar, Akyurt, Gölbaşı. Fiyat, yıl, kg sınırı, peşin ödeme, hassas tartı gibi iddialar YAZILMAZ."""

FIRMA = {
    "ad": "Ankara Hurdacı",
    "yetkililer": ["Yiğit Öztürk", "Oruç Öztürk"],
    "alan": "https://ankara-hurdaci.net.tr",
    "tel": "+905458710591", "tel_goster": "0545 871 05 91",
    "wa": "905458710591",   # WhatsApp ilk numara varsayıldı — teyit edilecek
    "gtm": "GTM-WDGC5X8Z",  # GA4 G-Q90XRMTBPH + Ads AW-18615800076 dönüşümleri GTM içinde (2026-12-05)
    "gtag_ids": [], "aw": "", "aw_tel": "", "aw_wa": "",
}

# slug, ad, ikon anahtarı, kart metni
HIZMETLER = [
    ("hurda-demir-alimi", "Hurda Demir Alımı", "demir", "İnşaat demiri, profil, sac, boru ve her türlü demir-çelik hurdasını adresinizden alıyoruz."),
    ("hurda-bakir-alimi", "Hurda Bakır Alımı", "bakir", "Bakır boru, bakır tel, sargı bakırı ve bakır içeren parçalar için arayın, değerini konuşalım."),
    ("hurda-aluminyum-alimi", "Hurda Alüminyum Alımı", "aluminyum", "Alüminyum doğrama, profil, levha, jant ve kutu gibi alüminyum hurdaları alıyoruz."),
    ("sari-hurda-alimi", "Sarı (Pirinç) Hurda Alımı", "sari", "Musluk, batarya, vana ve rakor gibi pirinç (sarı) hurdaları ayrı değerlendiriyoruz."),
    ("hurda-kablo-alimi", "Hurda Kablo Alımı", "kablo", "Bakır ve alüminyum damarlı, kalın ya da ince her türlü hurda kabloyu alıyoruz."),
    ("evden-isyerinden-hurda-alimi", "Ev, İş Yeri ve Şantiye Hurdası", "ev", "Beyaz eşya, kombi, klima, iş yeri tadilatı ve şantiye hurdalarını yerinden topluyoruz."),
]

# slug, ad, bulunma eki, konum, öne çıkan yerler, ilçeye özel paragraf
ILCELER = [
    ("cankaya", "Çankaya", "Çankaya'da", "Ankara'nın merkezi ve güneyi",
     ["Kızılay", "Bahçelievler", "Balgat", "Çukurambar", "Dikmen", "Ayrancı", "Kavaklıdere", "Oran", "Ümitköy", "Çayyolu"],
     "Çankaya, Ankara'nın en kalabalık ve en yoğun iş merkezlerine sahip ilçesi. Kızılay ve Kavaklıdere çevresindeki ofis ve dükkân tadilatları, Bahçelievler, Ayrancı ve Dikmen'deki eski binaların yenilenmesi, Ümitköy ve Çayyolu'ndaki sitelerde değişen beyaz eşya ve kombiler ilçedeki hurda çağrılarının büyük kısmını oluşturuyor. Yoğun caddelerde ve site otoparklarında yükleme yerini önceden konuşarak işi kısa sürede bitirmeye çalışıyoruz."),
    ("yenimahalle", "Yenimahalle", "Yenimahalle'de", "Ankara'nın batısı",
     ["Batıkent", "Demetevler", "Şentepe", "Karşıyaka", "Ostim", "İvedik", "Macunköy"],
     "Yenimahalle, Ostim ve İvedik gibi Ankara'nın en büyük sanayi bölgelerini barındıran bir ilçe. Atölye ve imalathanelerden çıkan talaş, kesim artığı, profil ve sac hurdaları; Batıkent ve Demetevler gibi yoğun konut bölgelerinden çıkan ev hurdaları burada en sık karşılaştığımız işler. Sanayi hurdalarında malzemeyi türüne göre ayırmak değeri doğrudan etkilediği için, mümkünse demir, bakır ve alüminyumu ayrı tutmanızı öneriyoruz."),
    ("kecioren", "Keçiören", "Keçiören'de", "Ankara'nın kuzeyi",
     ["Etlik", "Ovacık", "Bağlum", "Kalaba", "Aktepe", "Esertepe", "Yükseltepe", "Basınevler"],
     "Keçiören, Ankara'nın kuzeyinde, nüfusu yüksek ve kentsel dönüşümün yoğun yaşandığı bir ilçe. Yıkılan ve yenilenen binalardan çıkan demir, kapı, pencere ve tesisat hurdaları; evini yenileyenlerin eski beyaz eşya, kombi ve kalorifer peteği gibi hurdaları ilçedeki başlıca işler arasında. Dar ve yokuşlu sokaklarda araç yanaşmasını planlamak için adresi ve hurdanın binadaki yerini önceden soruyoruz."),
    ("cubuk", "Çubuk", "Çubuk'ta", "Ankara'nın kuzeydoğusu",
     [],
     "Çubuk, Ankara'nın kuzeydoğusunda, tarım ve hayvancılığın önemli olduğu, merkeze uzak köyleri de olan bir ilçe. Eski tarım aletleri, çit ve ağıl demirleri, sulama boruları, depo ve ahırlardan çıkan hurdalar burada sık karşılaştığımız malzemeler. Köylerden yapılan çağrılarda hurdanın yaklaşık miktarını ve aracın yanaşabileceği yeri önceden konuşarak tek seferde toplamayı planlıyoruz."),
    ("pursaklar", "Pursaklar", "Pursaklar'da", "Ankara'nın kuzeyi, Esenboğa yolu",
     [],
     "Pursaklar, Ankara'yı Esenboğa Havalimanı'na bağlayan yol üzerinde, son yıllarda hızla büyüyen bir ilçe. Yeni yapılaşmanın sürdüğü bölgelerde şantiye artıkları, inşaat demiri ve kalıp malzemeleri; yerleşik mahallelerde ise ev ve iş yeri hurdaları en sık aldığımız çağrılar. Şantiye hurdalarında malzemenin ne zaman ve hangi noktadan alınacağını şantiye sorumlusuyla birlikte planlıyoruz."),
    ("akyurt", "Akyurt", "Akyurt'ta", "Ankara'nın kuzeydoğusu, Esenboğa çevresi",
     [],
     "Akyurt, Ankara'nın kuzeydoğusunda, Esenboğa Havalimanı çevresinde yer alan; sanayi tesisleri, depolar ve köy yerleşimlerini bir arada barındıran bir ilçe. İşletmelerden çıkan makine ve kesim hurdaları, depo boşaltmaları ve köylerden gelen tarım aleti hurdaları burada en sık yaptığımız işler. Büyük miktarlarda yükleme düzenini ve malzemenin ayrılma durumunu önceden konuşmak işi hızlandırıyor."),
    ("golbasi", "Gölbaşı", "Gölbaşı'nda", "Ankara'nın güneyi, Mogan Gölü çevresi",
     [],
     "Gölbaşı, Ankara'nın güneyinde, Mogan ve Eymir gölleri çevresindeki villa ve site bölgeleriyle bilinen bir ilçe. İncek ve göl çevresindeki müstakil evlerden çıkan bahçe demiri, eski çit ve kapılar, tadilat sonrası tesisat hurdaları ve değişen beyaz eşyalar burada en sık karşılaştığımız işler. Müstakil evlerde hurdanın bahçede ya da depoda nerede durduğunu söylemeniz, yükleme süresini kısaltıyor."),
]
