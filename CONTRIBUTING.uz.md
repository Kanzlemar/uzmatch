# Hissa qo‘shish bo‘yicha qo‘llanma (Contributing Guide)

Uzmatch loyihasiga o‘z hissangizni qo‘shayotganingizdan xursandmiz! Savollar va pull request'larni o‘zbek yoki ingliz tilida yuborishingiz mumkin.

## 1. Ishni boshlashdan oldin

1. Mavjud muammolar (issues) va pull request'larni ko‘rib chiqing.
2. Agar yangi xatolikni tuzatish yoki funksiya qo‘shishni istasangiz, avval tegishli **Issue** oching yoki mavjudiga izoh qoldirib, boshqalar bilan muvofiqlashing.

## 2. Fork qilish va tarmoq (Branch) ochish

1. Repozitoriyani o‘z hisobingizga **Fork** qiling.
2. Asosiy kod paketi va Python testlari uchun **`main`** tarmog‘idan foydalanib yangi mavzu tarmog‘ini (topic branch) oching:
   ```sh
   git checkout -b feature/qidiruv-yaxshilanishi
   ```
   *(Eslatma: Brauzer demo sahifasi uchun alohida **`gh-pages`** tarmog‘i ishlatiladi).* 

## 3. O‘zgarishlarni kiritish va Testlardan o‘tkazish

Kodni o‘zgartirgandan so‘ng, lokal muhitda barcha testlar muvaffaqiyatli o‘tishini tekshiring.

Repozitoriy ildiz papkasidan turib quyidagi buyruqni ishga tushiring:

- macOS / Linux / Windows (Git Bash): 
  ```sh
  python -m unittest discover -s tests -v
  ```
- Windows (Command Prompt / PowerShell da `python` o‘rniga `py` ishlatilishi mumkin):
  ```sh
  py -m unittest discover -s tests -v
  ```

**Muvaffaqiyatli natija ko‘rinishi:**
Barcha testlar qatori `ok` bilan tugashi va xatoliklar soni `0` bo‘lishi kerak:
```text
test_all_spellings_share_a_key (tests.test_new_alphabet.NewAlphabetTests) ... ok
...
-----------------------------------------------------
Ran 24 tests in 0.035s

OK
```

## 4. Amaliy misol (Issue va PR hisoboti)

Aytaylik, quyidagi matn va so‘rov (query) bo‘yicha qidiruv xatosini tuzatyapsiz:

- **Muammo (Issue tavsifi):** "Qo‘qon shahridagi matnlarni topishda apostrof belgisi turlicha kelganda qidiruv mos tushmayapti."
- **Matn (Text):** `"Yoʻnalishlar: Qo‘qon, Қўқон, Qarshi"`
- **So‘rov (Query):** `"qoqon"`
- **Kutilayotgan asl diapazon (Expected original span):** `Qo‘qon` (indekslar: `14` dan `20` gacha)

## 5. Pull Request yuborish

1. O‘zgarishlarni commit qiling:
   ```sh
   git add .
   git commit -m "Fix loose search handling for Uzbek apostrophes in Qo'qon"
   ```
2. Fork qilingan repozitoriyaga push qiling:
   ```sh
   git push origin feature/qidiruv-yaxshilanishi
   ```
3. GitHub'da **Pull Request** oching va tavsifda tegishli issue raqamini bog‘lang (masalan: `Closes #16`). Paket o‘zgarishlari uchun bazaviy tarmoq sifatida `main` tanlanganiga e'tibor bering.
