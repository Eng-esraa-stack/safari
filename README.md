# لوحة مؤشرات منشآت جنوب سيناء (ArcGIS + GitHub Pages)

## محتويات المشروع
| الملف | الوظيفة |
|---|---|
| `index.html` | اللوحة: خريطة ArcGIS بصورة جوجل الفضائية + مؤشرات + رسوم + فلاتر + بحث |
| `config.js` | الإعدادات (عنوان اللوحة، رابط طبقة الاستبيان، أسماء المرافق) |
| `data/facilities_polygons.geojson` | حدود 1244 منشأة (WGS84) |
| `data/facilities_points.geojson` | نقاط المنشآت (للتجميع والبحث) |
| `tools/prepare_data.py` | سكربت تحويل الشيب فايل الأصلي إلى GeoJSON |

## النشر على GitHub
1. أنشئ Repository جديد (مثلاً `south-sinai-dashboard`) وارفع كل الملفات كما هي.
2. من **Settings → Pages** اختر Branch = `main` و Folder = `/ (root)` ثم Save.
3. بعد دقيقة يظهر الرابط: `https://USERNAME.github.io/south-sinai-dashboard/`

## العرض داخل Esri (ArcGIS Dashboards)
- في ArcGIS Dashboards أضف عنصر **Embedded Content** والصق رابط GitHub Pages (لازم https).
- أو افتح الرابط في أي Web AppBuilder / Experience Builder عبر عنصر Embed.

## بناء لوحة أصلية في ArcGIS Online (اختياري)
ارفع `southsinai0.zip` الأصلي من Content → Add item → Shapefile → Publish as hosted feature layer، ثم في Dashboards أضف:
- Indicator: Count (عدد المنشآت) و Sum لحقل `area_m2`.
- Serial chart: عدد حسب `sec_name_a`.
- Pie chart: حسب `tasnef_2` و `property`.
- Category selector / Filters على: القسم، التصنيف، حالة التشغيل `building_1`.
- Map + List.

## ربط استبيان السفاري (Survey123)
1. ارفع `Safari_Camps_Survey123.xlsx` في Survey123 Connect أو الموقع واعمل Publish.
2. من صفحة الـ Feature Layer انسخ رابط الطبقة (ينتهي بـ `/FeatureServer/0`).
3. ضعه في `config.js` داخل `surveyLayerUrl` وارفع التعديل — هتظهر المخيمات كعلامات برتقالية وعدّاد في المؤشرات.

## ملاحظات
- أسماء المرافق (كهرباء/غاز/مياه/صرف) تخمين لترتيب الحقول `connected_`, `connected1`, `connecte_1`, `connecte_2`؛ عدّلها في `config.js` لو مختلفة.
- تحويل: `number_of_` = عدد المباني، `number_of1` = عدد الأدوار، `building_e` = الارتفاع بالمتر (تفسير تقريبي).
- بلاطات جوجل المباشرة لا تتبع شروط استخدام جوجل رسمياً؛ للاستخدام الرسمي/العلني اختَر "صورة Esri الفضائية" من القائمة أو استخدم Google Maps Platform بترخيصها.
