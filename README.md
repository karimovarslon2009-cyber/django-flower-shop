# Gul do‘koni

[![Testlar](https://github.com/karimovarslon2009-cyber/django-flower-shop/actions/workflows/tests.yml/badge.svg)](https://github.com/karimovarslon2009-cyber/django-flower-shop/actions/workflows/tests.yml)

*Buketlar, kompozitsiyalar va yetkazib berish*

Tayyor Django sayti: bosh sahifa, katalog, murojaat formasi va to‘liq admin panel. Barcha matn, narx, rasm va savol-javoblarni kod yozmasdan admin paneldan o‘zgartirish mumkin.

![Bosh sahifa: kompyuterda](docs/bosh-sahifa.jpg)

<p align="center"><img src="docs/mobil.jpg" alt="Bosh sahifa: telefonda" width="300"></p>

## Imkoniyatlar

- **Saytga xos interaktiv bo‘lim:** buket konstruktori: gullarni qo‘shib-ayirasiz, buket rasmi va narx shu zahoti o‘zgaradi; “Shu buketni buyurtma qilish” tarkibni formaga o‘tkazadi.
- **Katalog:** bo‘limlar bo‘yicha filtr va qidiruv.
- **Murojaat formasi:** biznesga mos maydonlar, telefon va sanani tekshirish, spamdan himoya.
- **To‘lov:** naqd yoki karta o‘tkazmasi, chek yuklash va admin tomonidan tasdiqlash.
- **Admin panel:** sayt ma’lumoti, tugma va sarlavhalar, katalog, savol-javob va murojaatlar.
- **Moslashuvchan dizayn:** telefon, planshet va kompyuterda to‘g‘ri ko‘rinadi.
- **SEO:** `sitemap.xml` va `robots.txt`.

**Dizayn g‘oyasi:** kechki issiqxona: to‘q yashil fon, pushti va shaftoli ranglar, nozik Italiana sarlavhalari va Outfit matni; bosh sahifada jonli buket yig‘uvchi.

## Texnologiyalar

Python 3.10+, Django 5.2, SQLite, oddiy HTML, CSS va JavaScript (tashqi kutubxonalarsiz).

## Ishga tushirish

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_site
python manage.py createsuperuser
python manage.py runserver
```

Sayt: `http://127.0.0.1:8000/` · Katalog: `/katalog/` · Murojaat: `/aloqa/` · Admin: `/admin/`

Testlar: `python manage.py test`

## Admin panelda nimalar boshqariladi?

- **Biznes sayt ma’lumoti:** nom, sarlavha, tavsif, telefon, manzil, ish vaqti, Telegram/Instagram havolalari, asosiy rang, logo va hero rasmi, karta orqali to‘lov ko‘rsatmasi.
- **Mahsulotlar va xizmatlar:** nomi, bo‘limi, narxi, qisqa ma’lumoti (masalan, “45 daqiqa”), rasmi, ko‘rinishi va tartibi. Bo‘limlar katalogda filtr bo‘lib chiqadi.
- **Sayt yozuvlari (tugmalar va sarlavhalar):** asosiy tugma, katalog va aloqa sahifasi sarlavhalari, forma tugmasi, qidiruv yozuvi va boshqa matnlar. Ro‘yxatning o‘zida tahrirlanadi.
- **Savol va javoblar:** bosh sahifadagi savol-javoblar.
- **Murojaatlar:** mijoz xabarlari, holati, to‘lov usuli va chek; holatni ro‘yxatning o‘zida o‘zgartirish mumkin.

`seed_site` demo profil, sayt yozuvlari, katalog va savol-javoblarni kiritadi. Qayta ishga tushirilsa, admin panelda o‘zgartirilgan yozuvlarga tegmaydi. **Demo narxlar, telefon va manzil namunadir:** mijozga topshirishdan oldin haqiqiysiga almashtiring.

## Murojaat formasidagi maxsus maydonlar

- Buket yoki gul turi
- Yetkazish sanasi
- Qabul qiluvchi (ixtiyoriy)
- Yetkazish manzili

Bosh sahifadagi tanlovlar (`/aloqa/?topic=...`) formaga tayyor holda tushadi. O‘tib ketgan sana qabul qilinmaydi.

## To‘lov va chek

- To‘lov usullari: “Hozircha to‘lovsiz, avval kelishamiz”, naqd yoki karta o‘tkazmasi. Click/Payme kabi avtomatik to‘lov ulanmagan.
- Karta tanlansa, PNG/JPG/WEBP chek (5 MB gacha) talab qilinadi. Fayl turi server tomonida tekshiriladi.
- Cheklar `private_media/` papkasida saqlanadi va `/media/` orqali ochilmaydi. Ularni faqat admin xodim murojaat sahifasidagi “Chekni xavfsiz yuklab olish” havolasi orqali ko‘radi.
- Admin murojaatlarni belgilab, “To‘lovlarni tasdiqlash” yoki “Rad etish / qayta tekshirish” amalini bajaradi.

## Serverga joylash (production)

1. `.env.example` faylidan `.env` nusxasini oling, noyob `SECRET_KEY` yozing, `DEBUG=False`, `ALLOWED_HOSTS` ga domeningizni kiriting. Kalitsiz `DEBUG=False` rejimi ishga tushmaydi.
2. HTTPS ulangach `.env` ichida `HTTPS=True` va `CSRF_TRUSTED_ORIGINS=https://domeningiz.uz` qiling.
3. `python manage.py collectstatic`, so‘ng `staticfiles/` ni `/static/` va `media/` ni `/media/` manzilida web-server (masalan, Nginx) orqali ko‘rsating. `private_media/` papkasini hech qachon ochiq qilmang.
4. Saytni `gunicorn` yoki `waitress` kabi WSGI server orqali ishga tushiring.

## Muhim fayllar

- `business_sites/site_data.py` — boshlang‘ich matn, katalog, savol-javoblar va sahifa yorliqlari.
- `business_sites/forms.py` — murojaat formasi va tekshiruvlar.
- `templates/business_sites/home.html` — shu saytning bosh sahifasi.
- `static/business_sites/css/base.css` — umumiy poydevor; `site.css` — shu saytning dizayni.
- `static/business_sites/js/site.js` — shu saytga xos interaktiv qism.
- `static/business_sites/images/mark.svg` — belgi (logo yuklanmaguncha) va brauzer ikonkasi.

Shriftlar Google Fonts’dan yuklanadi; internet bo‘lmasa, tizim shriftlari ishlatiladi.
