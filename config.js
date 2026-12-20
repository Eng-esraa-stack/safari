// إعدادات اللوحة — عدّل هنا فقط
window.CONFIG = {
  title: "لوحة مؤشرات منشآت محافظة جنوب سيناء",

  // رابط طبقة استبيان السفاري (Survey123 → Feature Layer) بعد نشر الاستمارة.
  // مثال: "https://services.arcgis.com/XXXX/arcgis/rest/services/survey123_xxx/FeatureServer/0"
  // اتركه فارغاً لو لسه ما نشرتش الاستمارة.
  surveyLayerUrl: "",

  // (اختياري) مفتاح ArcGIS API Key لو خرائط Esri ظهرت بعلامة مائية أو طلبت تسجيل دخول
  apiKey: "",

  // أسماء المرافق (الحقول connected_ ... connecte_2 في الشيب فايل). عدّل الأسماء لو ترتيبها مختلف عندك.
  utilities: { elec: "كهرباء", gas: "غاز طبيعي", water: "مياه", sewer: "صرف صحي" }
};
