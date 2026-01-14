# Python’da Classlar va Obyektlar (Classes and Objects in Python)

---

## Ob‘ektga yo‘naltirilgan dasturlash (OOP) nima?

**Ob‘ektga yo‘naltirilgan dasturlash (OOP)** – bu dasturlashning bir usuli bo‘lib, unda kod **ob‘ektlar** deb ataladigan kichik, bir-biridan mustaqil qismlarga bo‘linadi. Har bir obyekt real hayotdagi biror narsani (masalan, mashina, kitob yoki odam) ifodalaydi va uning **xususiyatlari** (masalan, rangi, o‘lchami) hamda **harakatlari** (masalan, yurish, gapirish) ni o‘z ichiga oladi.

OOPdan foydalanishning asosiy afzalliklari:

- **Modullilik**: Kodni kichik qismlarga bo‘lish orqali uni tushunish va boshqarish osonlashadi.
- **Qayta ishlatish**: Bir marta yozilgan kodni boshqa joylarda takror ishlatish mumkin.
- **Oson boshqarish**: Katta loyihalarda kodni tartibli saqlash va yangilash osonlashadi.

**Misol:** Agar siz mashina haqida dastur yozayotgan bo‘lsangiz, mashinaning rangi, modeli, tezligi kabi xususiyatlarini va gaz berish, tormozlash kabi harakatlarini bir joyga to‘plashingiz mumkin. Bu xuddi haqiqiy mashinani tasvirlashga o‘xshaydi, lekin kod shaklida!

---

## Classlar (Sinflar) nima?

**Class** – bu obyektlar uchun shablon yoki loyiha. U qanday ma’lumotlarni (xususiyatlarni) va qanday harakatlarni (metodlarni) obyekt o‘z ichiga olishini belgilaydi. Classni xuddi uy qurish uchun chizma deb tasavvur qiling: chizmada devorlar, eshiklar va derazalar qayerda bo‘lishi ko‘rsatiladi, lekin u hali uy emas – faqat reja.

**Misol:** "Mashina" classi quyidagi xususiyatlarga ega bo‘lishi mumkin:

- Rang
- Model
- Tezlik

Va quyidagi harakatlarni bajarishi mumkin:

- Gaz berish
- Tormozlash

Class bir marta yoziladi va undan ko‘plab obyektlar yaratish mumkin.

---

## Obyektlar nima?

**Obyekt** – bu classdan yaratilgan konkret narsa. Agar class shablon bo‘lsa, obyekt uning haqiqiy namunasi. Har bir obyekt o‘ziga xos xususiyatlarga ega bo‘ladi, lekin classda belgilangan tuzilishga amal qiladi.

**Misol:** "Mashina" classidan "qizil Toyota" yoki "ko‘k Honda" kabi turli xil obyektlar yaratish mumkin. Har bir mashina o‘zining rangi, modeli va tezligiga ega bo‘ladi.

Obyektlar classning ko‘rsatmalariga amal qiladi, lekin har birining o‘ziga xos qiymatlari bo‘ladi.

---

## Classni e‘lon qilish

Python’da class yaratish uchun `class` kalit so‘zidan foydalanamiz. Keling, oddiy bir class e‘lon qilib ko‘ramiz:

```python
class Mashina:
    pass  # Hozircha hech narsa qo‘shmadik

```

Bu yerda `Mashina` degan class yaratdik, lekin u hali bo‘sh – xususiyatlari yoki metodlari yo‘q. `pass` so‘zi shunchaki "hech narsa yo‘q" degani.

---

## Konstruktorlar va boshlang‘ich sozlash

Classdan obyekt yaratilganda, uning dastlabki holatini belgilash kerak. Bu ishni **konstruktor** deb ataladigan maxsus metod bajaradi. Python’da konstruktor `__init__` deb nomlanadi va obyekt yaratilganda avtomatik ishga tushadi.

Keling, `Mashina` classiga konstruktor qo‘shamiz:

```python
class Mashina:
    def __init__(self, rang, model):
        self.rang = rang
        self.model = model
        self.tezlik = 0  # Boshlang‘ich tezlik 0

```

### Bu kod nima qiladi?

- `__init__` – konstruktor metodi.
- `self` – obyektning o‘ziga ishora qiladi (har bir metodda birinchi parametr sifatida keladi).
- `rang` va `model` – obyekt yaratilganda uzatiladigan qiymatlar.
- `self.rang`, `self.model`, `self.tezlik` – obyektning xususiyatlari.

**Misol:** "qizil Toyota" yaratmoqchi bo‘lsak, konstruktor shu qiymatlarni saqlaydi.

---

## Obyekt yaratish

Classdan obyekt yaratish uchun class nomini chaqiramiz va kerakli qiymatlarni uzatamiz:

```python
mening_mashinam = Mashina("qizil", "Toyota")

```

Bu yerda:

- `mening_mashinam` – yangi obyekt.
- `"qizil"` – obyektning rangi.
- `"Toyota"` – obyektning modeli.

Endi `mening_mashinam` degan obyektimiz bor, uning rangi "qizil", modeli "Toyota", va tezligi 0.

---

## Xususiyatlarga kirish

Obyektning xususiyatlarini ko‘rish yoki o‘zgartirish uchun nuqta (`.`) ishlatamiz:

```python
print(mening_mashinam.rang)    # "qizil"
print(mening_mashinam.model)   # "Toyota"
print(mening_mashinam.tezlik)  # 0
	
# Xususiyatni o‘zgartirish
mening_mashinam.tezlik = 50
print(mening_mashinam.tezlik)  # 50

```

Bu yerda biz obyektning xususiyatlarini o‘qidik va `tezlik` ni o‘zgartirdik. Bu xuddi mashinaning tezlik o‘lchagichini yangilashga o‘xshaydi!

---

## Metodlar: Obyektning harakatlari

**Metodlar** – bu class ichida yozilgan funksiyalar bo‘lib, obyektning harakatlarini ifodalaydi. Keling, `Mashina` classiga bir nechta metod qo‘shamiz:

```python
class Mashina:
    def __init__(self, rang, model):
        self.rang = rang
        self.model = model
        self.tezlik = 0

    def gaz_ber(self, miqdor):
        self.tezlik += miqdor

    def tormozla(self, miqdor):
        self.tezlik -= miqdor
        if self.tezlik < 0:
            self.tezlik = 0

```

### Bu kod nima qiladi?

- `gaz_ber` – tezlikni oshiradi (`miqdor` qancha ko‘p bo‘lsa, shuncha tezlik qo‘shiladi).
- `tormozla` – tezlikni kamaytiradi, lekin tezlik 0 dan pastga tushmaydi.

---

## Metodlarni chaqirish

Metodlarni ishlatish uchun nuqta (`.`) orqali ularga murojaat qilamiz:

```python
mening_mashinam = Mashina("qizil", "Toyota")

mening_mashinam.gaz_ber(20)
print(mening_mashinam.tezlik)  # 20

mening_mashinam.tormozla(10)
print(mening_mashinam.tezlik)  # 10

mening_mashinam.tormozla(15)
print(mening_mashinam.tezlik)  # 0

```

Bu yerda biz mashinaga gaz berdik, keyin tormozladik. Tezlik 0 dan pastga tushmasligini ham ko‘rdik.

---

## Class va obyekt o‘rtasidagi farq

- **Class**: Shablon – umumiy reja. Masalan, "Mashina" classi umumiy tuzilmani belgilaydi.
- **Obyekt**: Haqiqiy namuna – classdan yaratilgan konkret narsa. Masalan, "qizil Toyota" yoki "ko‘k Honda".

Class bir marta yoziladi, lekin undan ko‘p obyektlar yaratish mumkin.

---

## Meros (Inheritance): Classlardan kodni qayta ishlatish

**Meros** – bu bir classning boshqa classdan xususiyatlari va metodlarini olishi. Bu kodni takrorlamaslik uchun juda foydali.

Keling, "Transport" degan umumiy class yaratalik va undan "Mashina" va "Velosiped" classlarini meros qilib olamiz:

```python
class Transport:
    def __init__(self, rang):
        self.rang = rang

    def harakatlan(self):
        print("Harakatlanmoqda")

class Mashina(Transport):
    def __init__(self, rang, model):
        super().__init__(rang)  # Ota classning konstruktorini chaqiramiz
        self.model = model
        self.tezlik = 0

    def gaz_ber(self, miqdor):
        self.tezlik += miqdor

class Velosiped(Transport):
    def __init__(self, rang, tur):
        super().__init__(rang)
        self.tur = tur

```

### Bu kod nima qiladi?

- `Transport` – ota class (superclass), unda umumiy xususiyat (`rang`) va metod (`harakatlan`) bor.
- `Mashina` va `Velosiped` – farzand classlar (subclasslar), ular `Transport`dan meros oladi.
- `super()` – ota classning metodlariga murojaat qilish uchun ishlatiladi.

Obyektlar yaratib sinab ko‘ramiz:

```python
mashina = Mashina("qizil", "Toyota")
velosiped = Velosiped("yashil", "Sport")

print(mashina.rang)      # "qizil"
mashina.harakatlan()     # "Harakatlanmoqda"
print(velosiped.rang)    # "yashil"
velosiped.harakatlan()   # "Harakatlanmoqda"

```

---

## Polimorfizm: bir xil nom, turli xatti-harakat

**Polimorfizm** – bu bir xil nomdagi metodlarning turli classlarda turli tarzda ishlashi. Keling, `harakatlan` metodini har bir class uchun o‘zgartiramiz:

```python
class Transport:
    def __init__(self, rang):
        self.rang = rang

    def harakatlan(self):
        print("Harakatlanmoqda")

class Mashina(Transport):
    def harakatlan(self):
        print(f"{self.rang} mashina yo‘lda g‘ildirab ketyapti!")

class Velosiped(Transport):
    def harakatlan(self):
        print(f"{self.rang} velosiped pedalsiz ham yuradi!")

```

Obyektlar yaratib sinab ko‘ramiz:

```python
mashina = Mashina("qizil")
velosiped = Velosiped("yashil")

mashina.harakatlan()    # "qizil mashina yo‘lda g‘ildirab ketyapti!"
velosiped.harakatlan()  # "yashil velosiped pedalsiz ham yuradi!"

```

Bu yerda `harakatlan` metodi har bir classda o‘ziga xos tarzda ishlaydi. Bu polimorfizmning oddiy misoli.

---

## Inkapsulyatsiya: Ma‘lumotlarni yashirish

**Inkapsulyatsiya** – bu ma’lumotlarni tashqaridan himoya qilish va ularga faqat maxsus metodlar orqali kirishga ruxsat berish. Python’da xususiyatlarni yashirish uchun ikkita pastki chiziq (`__`) ishlatamiz:

```python
class Mashina:
    def __init__(self, rang, model):
        self.__rang = rang      # Yashirin xususiyat
        self.__model = model    # Yashirin xususiyat
        self.__tezlik = 0       # Yashirin xususiyat

    def get_rang(self):
        return self.__rang

    def set_rang(self, yangi_rang):
        self.__rang = yangi_rang

    def get_model(self):
        return self.__model

    def set_model(self, yangi_model):
        self.__model = yangi_model

    def get_tezlik(self):
        return self.__tezlik

    def set_tezlik(self, yangi_tezlik):
        if yangi_tezlik >= 0:
            self.__tezlik = yangi_tezlik
        else:
            print("Tezlik manfiy bo‘lishi mumkin emas!")

```

Obyekt yaratib sinab ko‘ramiz:

```python
mening_mashinam = Mashina("qizil", "Toyota")
print(mening_mashinam.get_rang())    # "qizil"
mening_mashinam.set_rang("ko‘k")
print(mening_mashinam.get_rang())    # "ko‘k"
mening_mashinam.set_tezlik(30)
print(mening_mashinam.get_tezlik())  # 30
mening_mashinam.set_tezlik(-10)      # "Tezlik manfiy bo‘lishi mumkin emas!"

```

### Bu nima uchun kerak?

- Ma’lumotlar xavfsiz bo‘ladi.
- Tashqaridan xususiyatlarni bevosita o‘zgartirib bo‘lmaydi, faqat metodlar orqali ishlanadi.
- Kodni boshqarish va yangilash osonlashadi.

---

## Statik Metodlar va Class metodlari

### Statik Metodlar

**Statik metodlar** classga tegishli bo‘lib, obyektga bog‘liq emas. Ular `@staticmethod` dekoratori bilan aniqlanadi va classdan to‘g‘ridan-to‘g‘ri chaqirilishi mumkin:

```python
class Mashina:
    @staticmethod
    def mashina_nima():
        print("Mashina – bu transport vositasi!")

```

Sinab ko‘ramiz:

```python
Mashina.mashina_nima()  # "Mashina – bu transport vositasi!"

```

### Class metodlari

**Class metodlari** classning o‘ziga kirish imkonini beradi va `@classmethod` bilan aniqlanadi. Ular classdan to‘g‘ridan-to‘g‘ri chaqiriladi va `cls` parametri orqali classga murojaat qiladi:

```python
class Mashina:
    __jami_mashinalar = 0  # Classga tegishli o‘zgaruvchi

    def __init__(self, rang):
        self.rang = rang
        Mashina.__jami_mashinalar += 1

    @classmethod
    def jami_mashinalar(cls):
        return cls.__jami_mashinalar

```

Sinab ko‘ramiz:

```python
m1 = Mashina("qizil")
m2 = Mashina("ko‘k")
print(Mashina.jami_mashinalar())  # 2

```

Bu yerda `jami_mashinalar` nechta mashina obyekti yaratilganini ko‘rsatadi.

---

## Amaliy misollar va mashqlar

O‘rganishni mustahkamlash uchun quyidagi amaliy misollar va mashqlarni bajarib ko‘ring:

### Misol 1: Talaba classi

- **Talaba** classi yarating.
- Xususiyatlari: ism, yosh, baho.
- Metodlari: o‘zini tanishtirish (ism va yoshni chiqaradi), bahoni yangilash.

```python
class Talaba:
    def __init__(self, ism, yosh, baho):
        self.ism = ism
        self.yosh = yosh
        self.baho = baho

    def tanishtir(self):
        print(f"Salom, mening ismim {self.ism}, yoshim {self.yosh} da.")

    def bahoni_yangila(self, yangi_baho):
        self.baho = yangi_baho
        print(f"Yangi baho: {self.baho}")

```

Sinab ko‘ramiz:

```python
talaba1 = Talaba("Ali", 20, 85)
talaba1.tanishtir()  # "Salom, mening ismim Ali, yoshim 20 da."
talaba1.bahoni_yangila(90)  # "Yangi baho: 90"

```

### Misol 2: Hayvon Classi va meros

- **Hayvon** degan ota class yarating.
- Undan **It** va **Mushuk** degan farzand classlar yarating.
- Har bir classda `ovoz_ber` degan metod bo‘lsin, lekin har bir hayvon o‘ziga xos ovoz chiqarsin.

```python
class Hayvon:
    def __init__(self, ism):
        self.ism = ism

    def ovoz_ber(self):
        print("Hayvon ovozi")

class It(Hayvon):
    def ovoz_ber(self):
        print(f"{self.ism} vov-vov deb ovoz beradi")

class Mushuk(Hayvon):
    def ovoz_ber(self):
        print(f"{self.ism} miyov deb ovoz beradi")

```

Sinab ko‘ramiz:

```python
it = It("Rex")
mushuk = Mushuk("Garfield")

it.ovoz_ber()    # "Rex vov-vov deb ovoz beradi"
mushuk.ovoz_ber()  # "Garfield miyov deb ovoz beradi"

```

### Mashqlar:

1. **Kitob** classi yarating.
    - Xususiyatlari: sarlavha, muallif, sahifalar soni.
    - Metodlari: kitob haqida ma’lumot chiqarish.
2. **Bank Hisobi** classi yarating.
    - Xususiyatlari: hisob raqami, balans.
    - Metodlari: pul qo‘shish, pul yechish, balansni ko‘rsatish.
3. **Geometrik Shakllar** uchun classlar yarating (masalan, Doira, Uchburchak).
    - Har bir shakl uchun maydon va perimetrni hisoblash metodlarini qo‘shing.

---