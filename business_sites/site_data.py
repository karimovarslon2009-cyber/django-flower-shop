"""Gul do‘koni: boshlang‘ich matn, katalog va savol-javoblar.

Admin panelda profil, katalog yoki savollar kiritilsa, saytda o‘shalar ko‘rinadi.
Narxlar namuna sifatida berilgan: ishga tushirishdan oldin haqiqiysiga almashtiring.
"""

# items: (nomi, tavsifi, narxi, bo‘limi, qisqa ma’lumot)   faq: (savol, javob)
SITE = {'slug': 'flower-shop',
 'title': 'Gul do‘koni',
 'category': 'Buketlar, kompozitsiyalar va yetkazib berish',
 'color': '#ff6f9a',
 'hero': 'Buketni o‘zingiz yig‘ing, biz chiroyli bog‘lab yetkazamiz',
 'description': 'Har kuni yangi gullar: atirgul, lola, piyon va xrizantema. Shahar bo‘ylab 2 soatda yetkazamiz, qabul qiluvchining surati bilan.',
 'phone': '+998 90 000 00 00',
 'address': 'Toshkent shahri',
 'hours': 'Har kuni, 08:00–22:00',
 'fonts': 'family=Italiana&family=Outfit:wght@400;500;600',
 'payments': True,
 'has_script': True,
 'labels': {'catalog': 'Buketlar',
            'cta': 'Buyurtma berish',
            'item': 'Buyurtma',
            'contact': 'Buket buyurtma qilish',
            'contact_text': 'Buket, sana va manzilni yozing. Florist yig‘ilgan buket suratini yuborib, tasdiqlaydi.',
            'catalog_text': 'Gul narxi mavsumga qarab o‘zgarishi mumkin. Qadoq va otkritka bepul.',
            'details': 'Buket va yetkazish',
            'submit': 'Buyurtma berish',
            'faq': 'Ko‘p so‘raladigan savollar',
            'visit': 'Do‘konga kirib tanlang',
            'visit_text': 'Gullarni o‘z ko‘zingiz bilan tanlab, buketni shu yerda yig‘dirishingiz mumkin.',
            'search': 'Atirgul, lola...',
            'note': ''},
 'items': [('Qizil atirgullar', '25 dona, lenta bilan.', '450 000 so‘m', 'Buketlar', '25 dona'),
           ('Bahor buketi', 'Lola va iris, mavsumiy.', '320 000 so‘m', 'Buketlar', '15 dona'),
           ('Piyonlar', 'Pushti piyonlar, may–iyun.', '550 000 so‘m', 'Buketlar', '9 dona'),
           ('Gul savati', 'Aralash kompozitsiya, savatda.', '600 000 so‘m', 'Kompozitsiyalar', 'o‘rta'),
           ('Qutidagi atirgullar', 'Shlyapa qutisida.', '480 000 so‘m', 'Kompozitsiyalar', '19 dona')],
 'faq': [('Qancha vaqtda yetkazasiz?', 'Shahar bo‘ylab 2 soat ichida. Aniq vaqtga yetkazish ham mumkin.'),
         ('Qabul qiluvchiga sir saqlaysizmi?', 'Ha, otkritkaga ismingizni yozmasdan yuborishimiz mumkin.'),
         ('Buket qancha turadi?', 'To‘g‘ri parvarishda 5–7 kun. Parvarish bo‘yicha qisqa yo‘riqnoma qo‘shib beramiz.')]}
