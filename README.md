# خريطة مخيمات وسناتر السفاري

| الملف | الوظيفة |
|---|---|
| `index.html` | خريطة ArcGIS بصورة جوجل الفضائية تعرض محتوى ملف الإكسل/CSV + بحث + قائمة جانبية |
| `data/safari_camps.csv` | البيانات اللي بتظهر تلقائياً عند فتح الصفحة |
| `data/Safari_Camps_Data.xlsx` | نفس البيانات بصيغة إكسل |
| `Safari_Camps_Survey123.xlsx` | تصميم الاستمارة الأصلي (للاستخدام في Survey123 فقط) |

## النشر
1. ارفعي كل الملفات على Repository في GitHub (مجلد `data` يفضل بنفس الاسم).
2. Settings → Pages → Branch: `main` / root.
3. افتحي `https://USERNAME.github.io/REPO/`.

## عرض أي ملف إكسل على الخريطة
اضغطي **رفع ملف Excel / CSV** في أعلى الصفحة. الملف لازم يحتوي أعمدة إحداثيات: `latitude` و`longitude` (أو `lat` و`lon`)، أو عمود `camp_location` بصيغة Survey123 (`28.1 34.4 0 0`). كل الأعمدة بتظهر في نافذة بيانات المخيم، والبحث بعمود `camp_name`.
