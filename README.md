Last updated: 2026-12-04

# مكتبة super_collections للغة APL

مكتبة super_collections للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `super_collections`.

## التثبيت

```
عمار مكتبة تحميل super_collections
```

أو من داخل مشروعك:

```apl
استورد super_collections
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `super_collections`، فلازم تكون متسطبة:

```
pip install super_collections
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سوبير_كوليكتيونس_JSON_ينكودير` | `super_collections.JSONEncoder` | دالة |
| `سوبير_كوليكتيونس_JSON_ينكودير_افتراضي` | `super_collections.JSONEncoder.default` | دالة |
| `سوبير_كوليكتيونس_جسون_ينكود` | `super_collections.json_encode` | دالة |
| `سوبير_كوليكتيونس_جلب_قائمة` | `super_collections.get_list` | دالة |
| `سوبير_كوليكتيونس_جلب_قاموس` | `super_collections.get_dict` | دالة |
| `سوبير_كوليكتيونس_سوبير_شيلف` | `super_collections.SuperShelf` | دالة |
| `سوبير_كوليكتيونس_سوبير_شيلف_ألحق` | `super_collections.SuperShelf.append` | دالة |
| `سوبير_كوليكتيونس_سوبير_شيلف_إلى_جسون` | `super_collections.SuperShelf.to_json` | دالة |
| `سوبير_كوليكتيونس_سوبير_شيلف_إلى_هجسون` | `super_collections.SuperShelf.to_hjson` | دالة |
| `سوبير_كوليكتيونس_سوبير_شيلف_جد` | `super_collections.SuperShelf.find` | دالة |
| `سوبير_كوليكتيونس_سوبير_قائمة` | `super_collections.SuperList` | دالة |
| `سوبير_كوليكتيونس_سوبير_قائمة_إلى_جسون` | `super_collections.SuperList.to_json` | دالة |
| `سوبير_كوليكتيونس_سوبير_قائمة_إلى_هجسون` | `super_collections.SuperList.to_hjson` | دالة |
| `سوبير_كوليكتيونس_سوبير_قائمة_مدّد` | `super_collections.SuperList.extend` | دالة |
| `سوبير_كوليكتيونس_سوبير_قاموس` | `super_collections.SuperDict` | دالة |
| `سوبير_كوليكتيونس_سوبير_قاموس_إلى_جسون` | `super_collections.SuperDict.to_json` | دالة |
| `سوبير_كوليكتيونس_سوبير_قاموس_إلى_هجسون` | `super_collections.SuperDict.to_hjson` | دالة |
| `سوبير_كوليكتيونس_سوبير_قاموس_بروبيرتيس` | `super_collections.SuperDict.properties` | دالة |
| `سوبير_كوليكتيونس_سوبير_قاموس_حدّث` | `super_collections.SuperDict.update` | دالة |
| `سوبير_كوليكتيونس_سوبير_كوليكت` | `super_collections.super_collect` | دالة |
| `سوبير_كوليكتيونس_سوبير_كوليكتيون` | `super_collections.SuperCollection` | دالة |
| `سوبير_كوليكتيونس_سوبير_كوليكتيون_إلى_جسون` | `super_collections.SuperCollection.to_json` | دالة |
| `سوبير_كوليكتيونس_سوبير_كوليكتيون_إلى_هجسون` | `super_collections.SuperCollection.to_hjson` | دالة |
| `سوبير_كوليكتيونس_سوبير_كوليكتيون_كوليكت` | `super_collections.SuperCollection.collect` | دالة |
| `سوبير_كوليكتيونس_شيلف_سيل` | `super_collections.shelf.Cell` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف` | `super_collections.shelf.Shelf` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_ألحق` | `super_collections.shelf.Shelf.append` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_اسحب` | `super_collections.shelf.Shelf.pop` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_جلب` | `super_collections.shelf.Shelf.get` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_جلب_فهرس` | `super_collections.shelf.Shelf.get_index` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_جلب_لابيل` | `super_collections.shelf.Shelf.get_label` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_حدّث` | `super_collections.shelf.Shelf.update` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_رينام` | `super_collections.shelf.Shelf.rename` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_سيلس` | `super_collections.shelf.Shelf.cells` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_عناصر` | `super_collections.shelf.Shelf.items` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_فروم_قائمة` | `super_collections.shelf.Shelf.from_list` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_فروم_قاموس` | `super_collections.shelf.Shelf.from_dict` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_قيم` | `super_collections.shelf.Shelf.values` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_لابيلس` | `super_collections.shelf.Shelf.labels` | دالة |
| `سوبير_كوليكتيونس_شيلف_شيلف_مفاتيح` | `super_collections.shelf.Shelf.keys` | دالة |
| `سوبير_كوليكتيونس_هل_يليمينتاري_نوع` | `super_collections.is_elementary_type` | دالة |
| `سوبير_كوليكتيونس_يامل_سوبورت` | `super_collections.yaml_support` | دالة |
