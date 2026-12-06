# صفحة أغلفة البحث — خطوات الرفع على نُدرس معًا

الفولدر ده (`covers/`) صفحة مستقلة جاهزة. مش بيلمس أي ملف موجود في الموقع.

## الرفع من موقع GitHub (من غير أوامر)
1. افتح https://github.com/mahdi2hassan/nudrusm3an
2. اضغط **Add file** ثم **Upload files**.
3. فك ضغط `covers_page_for_repo.zip` عندك، واسحب فولدر **covers** كامل (بمحتوياته) إلى صفحة الرفع.
   - لو المتصفح رفض سحب فولدر: ارفعه على مرحلتين — مرة ملف `covers/index.html` و`covers/build_page.py` و`covers/README-upload.md`، ومرة فولدر `covers/img`.
4. تحت اكتب في **Commit changes**: `add covers gallery page`
5. اختار **Create a new branch for this commit** واسمها `covers-page`، واضغط **Propose changes**، وبعدها **Create pull request**.
6. Vercel هيعمل Preview deployment تلقائي للبرانش، واللينك بيظهر في الـPR على GitHub.
7. بعد المراجعة، اعمل **Merge** عشان يبقى لايف على `https://nudrusm3an.vercel.app/covers`.

## الرفع من سطر الأوامر
```bash
git clone https://github.com/mahdi2hassan/nudrusm3an.git
cd nudrusm3an
git checkout -b covers-page
# انسخ فولدر covers هنا (بحيث يبقى nudrusm3an/covers)
git add covers
git commit -m "add covers gallery page"
git push -u origin covers-page
```

## المميزات
- ١٥٠ غلافًا (٣٠ شكلًا × ٥ ألوان)، مرقّمة بقاعدة الكتالوج.
- كل غلاف زرار: بيفتح تفاصيله + تنبيه التأكيد + زرار واتساب على 01007586279 برسالة فيها رقم الغلاف.
- لينك مباشر لأي غلاف: `https://nudrusm3an.vercel.app/covers/#58` يفتح غلاف ٥٨ على طول.
- الصور في `covers/img/` مضغوطة للعرض (٦٢٠ بكسل عرض). ملفات الطباعة ١٢٤٠×١٧٥٣ عند المستر مهدي.
- لتحديث الأغلفة: بدّل الصور في `covers/img/` وشغّل `python3 covers/build_page.py`.
