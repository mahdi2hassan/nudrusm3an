# صفحة أغلفة البحث — نُدرس معًا

الصفحة عايشة هنا: `research/` → https://nudrusm3an.vercel.app/research/
الصور في `research/Img/` (١٥٠ صورة، ٦٢٠ بكسل عرض، مرقّمة 001.jpg … 150.jpg).

## إيه اللي اتغيّر في النسخة دي
- مسارات الصور بقت `Img/001.jpg` … `Img/150.jpg` بحرف **I** كبير، زي اسم الفولدر اللي أنت عملته. قبل كده كانت `img/` صغيرة، عشان كده الصور ما كانتش بتظهر على الموقع.
- الألوان بقت شرايح قطرية في ركن الغلاف بدل الدواير: خمس شرايح، كل واحدة زرار وفيها رقم الغلاف، واللون المختار بيبان عليه رقمه في دايرة بيضا.
- لو الصفحة اتحركت مكان تاني، فيه بديل احتياطي في الكود بيجرّب `/research/Img/` و`../research/Img/` و`img/` أوتوماتيك.

## الرفع
الصور مرفوعة خلاص، محتاج ترفع الملفات التلاتة بس: `index.html` و`build_page.py` و`README-upload.md`.

1. افتح https://github.com/mahdi2hassan/nudrusm3an/tree/main/research
2. **Add file** ← **Upload files**.
3. اسحب الملفات التلاتة (من غير فولدر Img) ← **Commit changes**.
4. اختار **Create a new branch** واسمها `research-paths`، وبعدها **Propose changes** ← **Create pull request**.
5. Vercel هيعمل Preview deployment للبرانش، واللينك بيظهر في الـPR. اتفرج عليه، ولو تمام اعمل **Merge** عشان يبقى لايف على `https://nudrusm3an.vercel.app/research`.

### لو بترفع من سطر الأوامر
```bash
git clone https://github.com/mahdi2hassan/nudrusm3an.git
cd nudrusm3an
git checkout -b research-paths
# انسخ الملفات التلاتة جوه فولدر research
git add research/index.html research/build_page.py research/README-upload.md
git commit -m "fix cover image paths to research/Img"
git push -u origin research-paths
```

## المميزات
- ١٥٠ غلافًا (٣٠ شكلًا × ٥ ألوان)، مرقّمة بقاعدة الكتالوج: رقم الغلاف = (رقم الشكل − ١) × ٥ + رقم اللون.
- كل غلاف زرار: بيفتح تفاصيله + تنبيه التأكيد + زرار واتساب على 01007586279 برسالة فيها رقم الغلاف والشكل واللون.
- لينك مباشر لأي غلاف: `https://nudrusm3an.vercel.app/research/#58` يفتح غلاف ٥٨ على طول.
- ملفات الطباعة ١٢٤٠×١٧٥٣ عند المستر مهدي.

## ملاحظتين صغيرين
- جوه `research/Img/` فيه ملف اسمه `1` مش صورة (مش من الـ150). سايبه زي ما هو.
- لتحديث الأغلفة بعدين: بدّل الصور في `research/Img/` بنفس الأرقام وشغّل `python3 research/build_page.py`.
