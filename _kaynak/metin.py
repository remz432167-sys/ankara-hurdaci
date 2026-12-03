# -*- coding: utf-8 -*-
"""Hizmet metinleri. Fiyat rakamı, peşin ödeme, hassas tartı, yıl, minimum miktar gibi teyitsiz iddia yok."""

HIZMET_METIN = {
    "hurda-demir-alimi": {
        "title": "Ankara Hurda Demir Alımı | Ankara Hurdacı",
        "desc": "Ankara hurda demir alımı: inşaat demiri, profil, sac, boru ve demir-çelik hurdaları adresinizden alınır. Çankaya, Yenimahalle, Keçiören ve çevresi. 0545 871 05 91",
        "h1": "Ankara Hurda Demir Alımı",
        "giris": "Evinizde, iş yerinizde ya da şantiyenizde biriken demir hurdasını adresinizden alıyoruz. Arayın, hurdanın türünü ve yaklaşık miktarını söyleyin, alımı birlikte planlayalım.",
        "bolumler": [
            ("Hangi demir hurdalarını alıyoruz?", "İnşaat demiri ve filiz artıkları, kutu ve köşebent profiller, sac levhalar, borular, eski kapı ve pencere demirleri, bahçe çitleri, raf ve dolap iskeletleri, kalorifer petekleri, makine gövdeleri ve döküm parçalar demir hurdası olarak değerlendirdiğimiz malzemeler arasında. Paslı ya da boyalı olması demirin hurda olarak değerlendirilmesine engel değildir."),
            ("Demir hurdasının değerini ne belirler?", "Demir hurdası genellikle ağırlık üzerinden değerlendirilir. Malzemenin kalınlığı, temizliği ve içinde demir dışı malzeme bulunup bulunmadığı değeri etkiler. Örneğin beton artığı, ahşap ya da plastik karışmış demir, temiz demire göre daha düşük değerlendirilir. Hurda fiyatları piyasaya göre sık değiştiği için güncel değeri telefonda malzemeyi dinledikten sonra söylüyoruz."),
            ("Kentsel dönüşüm ve tadilat hurdaları", "Ankara'da yıkılan ve yenilenen binalardan önemli miktarda demir hurdası çıkıyor. Bina yıkımı öncesinde sökülen kapı, pencere, korkuluk ve tesisat demirleri ile tadilat sırasında çıkan profil ve sac artıkları için yerinde alım yapıyoruz. Malzemenin binadaki yeri ve aracın yanaşabileceği nokta bilinirse yükleme daha hızlı tamamlanır."),
            ("Demiri ayırmanın faydası", "Demir, bakır, alüminyum ve sarı gibi metaller farklı değerlerde değerlendirildiği için hurdanızı türüne göre ayırmanız toplam değeri artırabilir. Ayırma imkânınız yoksa sorun değil; malzemeyi görerek hangi kısımların ayrı değerlendirilebileceğini size söylüyoruz."),
        ],
        "sss": [
            ("Hurda demiri adresten alıyor musunuz?", "Evet. Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt ve Gölbaşı'nda adresinize gelip alıyoruz."),
            ("Hurda demir kilosu ne kadar?", "Fiyat piyasaya ve malzemenin durumuna göre değişir. Arayıp malzemeyi tarif ettiğinizde güncel değeri söylüyoruz."),
            ("Paslı demir alınır mı?", "Evet. Paslı ya da boyalı demir de hurda olarak değerlendirilir."),
        ],
    },
    "hurda-bakir-alimi": {
        "title": "Ankara Hurda Bakır Alımı | Ankara Hurdacı",
        "desc": "Ankara hurda bakır alımı: bakır boru, tel, sargı bakırı, radyatör ve bakırlı parçalar. Adresinizden alım için arayın: 0545 871 05 91",
        "h1": "Ankara Hurda Bakır Alımı",
        "giris": "Bakır, hurda metaller arasında değeri en yüksek olanlardan biri. Elinizdeki bakır hurdasını türüne göre doğru değerlendirmek için arayın.",
        "bolumler": [
            ("Hangi bakır hurdalarını alıyoruz?", "Tesisat ve klima bakır boruları, soyulmuş bakır tel, motor ve trafo sargı bakırı, bakır levha ve şeritler, bakır radyatör ve petekler, bakır kaplar ile içinde bakır bulunan elektrik parçaları değerlendirdiğimiz bakır hurdaları arasında."),
            ("Bakırın türü değeri etkiler", "Hurda bakır tek tip değildir. Temiz ve parlak soyulmuş tel, boyalı ya da lehimli boru, sargı bakırı ve radyatör bakırı farklı değerlendirilir. Bakırın üzerinde izolasyon, pirinç rakor, demir bağlantı ya da kirlilik bulunması da değeri düşürebilir. Bu nedenle bakır hurdanızı mümkünse türüne göre ayrı tutmanızı öneriyoruz."),
            ("Klima ve kombi bakırları", "Sökülen klimaların bakır boruları ve radyatörleri, eski kombi ve şofbenlerin bakır eşanjörleri sık karşılaştığımız bakır kaynaklarıdır. Cihazı bütün olarak mı yoksa sökülmüş parçalar halinde mi vereceğinizi önceden söylemeniz, değerlendirmeyi kolaylaştırır."),
            ("Kablo içindeki bakır", "Kablolar da içerdikleri bakır nedeniyle değerlidir; ancak izolasyonlu kablo ile soyulmuş bakır tel farklı değerlendirilir. Kablolar hakkında ayrıntılı bilgi için hurda kablo alımı sayfamıza bakabilirsiniz."),
        ],
        "sss": [
            ("Hurda bakır kilosu ne kadar?", "Bakır fiyatı piyasaya ve bakırın türüne göre değişir. Malzemeyi tarif ettiğinizde ya da fotoğrafını gönderdiğinizde güncel değeri söylüyoruz."),
            ("Az miktarda bakır için de geliyor musunuz?", "Arayıp miktarı söyleyin; adresinize ve diğer hurdalarınıza göre en uygun alımı birlikte planlayalım."),
            ("Fotoğraf göndererek fiyat alabilir miyim?", "Evet. WhatsApp'tan fotoğraf göndermeniz, malzemeyi değerlendirmemizi kolaylaştırır."),
        ],
    },
    "hurda-aluminyum-alimi": {
        "title": "Ankara Hurda Alüminyum Alımı | Ankara Hurdacı",
        "desc": "Ankara hurda alüminyum alımı: doğrama, profil, levha, jant, kutu ve alüminyum parçalar adresinizden alınır. Hemen arayın: 0545 871 05 91",
        "h1": "Ankara Hurda Alüminyum Alımı",
        "giris": "Alüminyum doğrama, profil, levha ya da jant; elinizdeki alüminyum hurdayı adresinizden alıyoruz. Türünü ve miktarını söyleyin, değerini konuşalım.",
        "bolumler": [
            ("Hangi alüminyum hurdalarını alıyoruz?", "Pencere ve kapı doğramaları, cephe ve vitrin profilleri, alüminyum levha ve saclar, araç jantları, içecek kutuları, alüminyum radyatörler, merdiven ve iskele parçaları ile mutfak eşyaları değerlendirdiğimiz alüminyum hurdaları arasında."),
            ("Alüminyumun değerini ne belirler?", "Alüminyum hurdası; profil, levha, döküm, jant ya da kutu olmasına göre farklı değerlendirilir. Üzerinde cam, conta, plastik, ahşap ya da demir bağlantı bulunan alüminyum, temiz alüminyuma göre daha düşük değerlendirilir. Doğramalardan camı ve fitilleri ayırmak, değeri artırmanın en kolay yoludur."),
            ("Doğrama değişimi ve tadilat", "Ev ya da iş yerinde pencere, kapı ve vitrin değişiminden sonra çıkan eski alüminyum doğramalar sık aldığımız hurdalardandır. Doğramaları tadilat ekibinin söktüğü noktada biriktirirseniz alımı tek seferde ve hızlıca yapabiliriz."),
            ("Alüminyumu diğer metallerden ayırın", "Alüminyum hafif ve mıknatıs tutmayan bir metaldir. Mıknatıs tutmayan ama sarı renkli parçalar genellikle pirinç (sarı), kırmızımsı olanlar bakırdır. Bu basit ayrım, hurdanızın toplam değerini doğru belirlemeye yardımcı olur."),
        ],
        "sss": [
            ("Camlı alüminyum doğrama alınır mı?", "Evet, ancak cam ve contalar ayrılırsa değeri daha yüksek olur. Durumu telefonda konuşalım."),
            ("Araç jantı alıyor musunuz?", "Evet, alüminyum jantlar ayrı değerlendirilir. Lastikli olup olmadığını söylemeniz yeterli."),
            ("Alüminyum kutu alıyor musunuz?", "Evet. Miktarı söyleyin, diğer hurdalarınızla birlikte almayı planlayalım."),
        ],
    },
    "sari-hurda-alimi": {
        "title": "Ankara Sarı (Pirinç) Hurda Alımı | Ankara Hurdacı",
        "desc": "Ankara sarı hurda (pirinç) alımı: musluk, batarya, vana, rakor ve pirinç parçalar. Adresinizden alım için arayın: 0545 871 05 91",
        "h1": "Sarı (Pirinç) Hurda Alımı",
        "giris": "Musluk, batarya, vana ve rakor gibi sarı (pirinç) hurdalar, demirden ayrı ve daha yüksek değerlendirilir. Elinizdeki sarı hurdayı ayrı tutun, adresinizden alalım.",
        "bolumler": [
            ("Sarı hurda nedir?", "Halk arasında \"sarı\" denilen hurda, bakır ve çinko alaşımı olan pirinçtir. Rengi sarımsı altın tonundadır ve mıknatıs tutmaz. Su tesisatında kullanılan musluk, batarya, vana, rakor ve sayaç gövdeleri, kapı kolları, eski avize parçaları ve süs eşyaları en yaygın sarı hurda kaynaklarıdır."),
            ("Hangi sarı hurdaları alıyoruz?", "Banyo ve mutfak bataryaları, musluklar, küresel vanalar, rakor ve nipeller, su sayacı gövdeleri, pirinç kapı kolları ve menteşeler, pirinç talaşı ve torna artıkları ile pirinç döküm parçalar değerlendirdiğimiz sarı hurdalar arasında."),
            ("Değeri ne etkiler?", "Sarı hurdanın içinde plastik, lastik conta, demir vida ya da krom kaplama bulunması değeri etkileyebilir. Talaş halindeki pirinç ile parça halindeki pirinç de farklı değerlendirilir. Tesisat yenilemesinden çıkan sarı parçaları diğer hurdalardan ayrı bir torbada biriktirmeniz en doğrusudur."),
            ("Tesisat yenilemesinden sonra", "Banyo ve mutfak yenilemelerinde, kalorifer ve su tesisatı değişimlerinde önemli miktarda sarı hurda çıkabilir. Usta işini bitirdikten sonra sökülen parçaları atmak yerine bizi arayın; demir, bakır ve sarı parçaları birlikte değerlendirelim."),
        ],
        "sss": [
            ("Sarı ile bakır aynı mı değerlendirilir?", "Hayır. Pirinç (sarı) ve bakır farklı metallerdir ve ayrı değerlendirilir."),
            ("Kromlu batarya sarı hurda sayılır mı?", "Çoğu kromlu batarya pirinç gövdelidir ve sarı hurda olarak değerlendirilir; ancak kaplama ve iç parçalar değeri etkileyebilir."),
            ("Az miktarda sarı hurda için arayabilir miyim?", "Evet, diğer hurdalarınızla birlikte almayı planlayabiliriz."),
        ],
    },
    "hurda-kablo-alimi": {
        "title": "Ankara Hurda Kablo Alımı | Ankara Hurdacı",
        "desc": "Ankara hurda kablo alımı: bakır ve alüminyum damarlı, ince ve kalın her türlü hurda kablo. Adresinizden alım: 0545 871 05 91",
        "h1": "Ankara Hurda Kablo Alımı",
        "giris": "Tadilattan, şantiyeden ya da iş yerinden çıkan hurda kabloları alıyoruz. Kablonun türünü ve yaklaşık miktarını söyleyin, değerini konuşalım.",
        "bolumler": [
            ("Hangi kabloları alıyoruz?", "Bina elektrik tesisatı kabloları, enerji ve güç kabloları, NYY ve NYM gibi kalın kablolar, uzatma ve cihaz kabloları, bilgisayar ve iletişim kabloları ile alüminyum damarlı kablolar değerlendirdiğimiz hurda kablolar arasında."),
            ("Kablonun değerini ne belirler?", "Hurda kablonun değeri, içindeki metalin türüne ve oranına bağlıdır. Kalın, bakır damarlı enerji kabloları ince cihaz kablolarına göre daha fazla bakır içerir ve daha yüksek değerlendirilir. Alüminyum damarlı kablolar ise bakırlılara göre daha düşük değerlendirilir. Kabloyu türüne göre ayırmak, doğru değerlendirme için faydalıdır."),
            ("Kablo yakmayın", "Kabloların izolasyonunu yakarak bakırı çıkarmak hem çevreye ve sağlığa zararlıdır hem de bakırın kalitesini düşürür. Kabloları olduğu gibi bize verin; değerlendirmeyi kablonun türüne göre yapıyoruz."),
            ("Şantiye ve iş yeri kabloları", "Elektrik tesisatı yenilenen binalar, taşınan ofisler, sökülen makineler ve tamamlanan şantiyelerden çıkan kablolar için yerinde alım yapıyoruz. Büyük makaralar ya da uzun kablolar varsa bunu önceden söylemeniz yükleme planı için önemlidir."),
        ],
        "sss": [
            ("Hurda kablo kilosu ne kadar?", "Kablonun türüne ve içindeki metale göre değişir. Fotoğraf gönderirseniz ya da tarif ederseniz güncel değeri söylüyoruz."),
            ("İnce kablolar da alınır mı?", "Evet, ince kablolar da alınır; kalın kablolara göre farklı değerlendirilir."),
            ("Kabloyu soymam gerekir mi?", "Hayır. Kabloyu olduğu gibi alıyoruz. Soyulmuş bakır ayrıca değerlendirilir."),
        ],
    },
    "evden-isyerinden-hurda-alimi": {
        "title": "Ankara Evden, İş Yerinden ve Şantiyeden Hurda Alımı | Ankara Hurdacı",
        "desc": "Ankara'da evden, iş yerinden ve şantiyeden hurda alımı: beyaz eşya, kombi, klima, petek, tadilat ve şantiye hurdaları. Arayın: 0545 871 05 91",
        "h1": "Ev, İş Yeri ve Şantiye Hurdası Alımı",
        "giris": "Evinizi, iş yerinizi ya da deponuzu boşaltırken çıkan hurdaları tek seferde alıyoruz. Beyaz eşyadan kombiye, tadilat artığından şantiye demirine kadar arayın, planlayalım.",
        "bolumler": [
            ("Evden hurda alımı", "Çalışmayan buzdolabı, çamaşır ve bulaşık makinesi, fırın, eski kombi ve şofben, klima iç ve dış üniteleri, kalorifer petekleri, metal mobilyalar ve bisiklet gibi ev hurdalarını adresinizden alıyoruz. Taşınma, ev yenileme ya da depo boşaltma sırasında çıkan hurdaları tek seferde toplamak için miktarı önceden söylemeniz yeterli."),
            ("İş yeri ve depo hurdası", "Ofis, dükkân, atölye ve depolardan çıkan metal raflar, dolaplar, eski makineler, jeneratör ve kompresör gibi cihazlar, kablo ve tesisat artıkları ile metal ambalajlar için yerinde alım yapıyoruz. İş yerinizin çalışma saatlerini aksatmamak için alım zamanını sizinle birlikte belirliyoruz."),
            ("Şantiye ve inşaat hurdası", "Kaba inşaattan kalan demir, kalıp ve iskele parçaları, profil ve sac artıkları, tesisat ve kablo atıkları şantiyelerde biriken başlıca hurdalardır. Şantiye sorumlusuyla alım noktasını ve zamanını önceden netleştirerek yüklemeyi şantiye işleyişini aksatmadan yapmaya çalışıyoruz."),
            ("Yükleme ve taşıma", "Hurdanın binanın hangi katında, bodrumda, bahçede ya da depoda olduğunu, aracın ne kadar yaklaşabileceğini önceden söylemeniz işin daha hızlı tamamlanmasını sağlar. Ağır ya da hacimli eşyalar için yükleme şeklini çağrı sırasında konuşuyoruz."),
        ],
        "sss": [
            ("Çalışmayan beyaz eşyayı alıyor musunuz?", "Evet. Çalışmayan buzdolabı, çamaşır makinesi, fırın gibi beyaz eşyaları hurda olarak alıyoruz."),
            ("Kombi ve klima alıyor musunuz?", "Evet. Eski kombi, şofben ve klima ünitelerini hurda olarak değerlendiriyoruz."),
            ("Şantiyeden düzenli alım yapıyor musunuz?", "Şantiyenizin ihtiyacına göre alım zamanlarını birlikte planlayabiliriz; arayıp konuşalım."),
        ],
    },
}

ORTAK = [
    ("Nasıl fiyat alırsınız?", "Hurdanın türünü, yaklaşık miktarını ve bulunduğu adresi telefonda ya da WhatsApp'tan iletin. Mümkünse birkaç fotoğraf gönderin. Malzemeyi değerlendirip size güncel değeri söylüyoruz; alımı da uygun gün ve saate planlıyoruz. Alımı adresinizden yapıyor, ödemeyi kapıda, hurdayı teslim aldığımız anda yapıyoruz. Hurda fiyatları piyasaya göre sık değiştiği için sitede sabit fiyat yayınlamıyoruz."),
    ("Hizmet verdiğimiz ilçeler", "Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt ve Gölbaşı'nda adresinize gelip hurda alıyoruz. Bulunduğunuz mahalleyi ve hurdanın binadaki yerini söylemeniz, aracın doğru noktaya yanaşmasını ve yüklemenin hızlı tamamlanmasını sağlar."),
]

ORTAK.append(("Hurdayı hazırlarken dikkat edilecekler", "Hurdaları mümkünse türlerine göre ayrı yığınlar ya da torbalar halinde biriktirin. Keskin kenarlı sac ve profilleri üst üste düzgünce koyun, küçük parçaları kova ya da çuval içinde toplayın. Cihazların içinde gaz, yağ ya da su kalmışsa bunu önceden söyleyin. Ağır parçaları kendiniz taşımaya çalışmayın; yükleme sırasında birlikte hallederiz. Bu küçük hazırlıklar hem alımı hızlandırır hem de malzemenin doğru değerlendirilmesini sağlar."))

ANA_SSS = [
    ("Ankara'da hangi ilçelere geliyorsunuz?", "Çankaya, Yenimahalle, Keçiören, Çubuk, Pursaklar, Akyurt ve Gölbaşı'nda adresinize gelip hurda alıyoruz."),
    ("Hangi hurdaları alıyorsunuz?", "Demir, bakır, alüminyum, sarı (pirinç), kablo ile ev, iş yeri ve şantiye hurdalarını alıyoruz."),
    ("Hurda fiyatını nasıl öğrenebilirim?", "Hurdanın türünü ve miktarını telefonda anlatın ya da WhatsApp'tan fotoğraf gönderin; güncel değeri söyleyelim."),
    ("Ödemeyi ne zaman yapıyorsunuz?", "Ödemeyi kapıda, hurdayı adresinizden teslim aldığımız anda yapıyoruz."),
    ("Hurdaları ayırmam gerekir mi?", "Zorunlu değil, ancak demir, bakır, alüminyum ve sarıyı ayrı tutmak hurdanızın toplam değerini artırabilir."),
    ("Size nasıl ulaşabilirim?", "0545 871 05 91 ve 0536 969 04 13 numaralarından arayabilir ya da WhatsApp'tan yazabilirsiniz."),
]
