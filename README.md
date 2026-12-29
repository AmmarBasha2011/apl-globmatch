Last updated: 2026-12-07

# مكتبة globmatch للغة APL

مكتبة globmatch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `globmatch`.

## التثبيت

```
عمار مكتبة تحميل globmatch
```

أو من داخل مشروعك:

```apl
استورد globmatch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `globmatch`، فلازم تكون متسطبة:

```
pip install globmatch
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 6، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جلوبماتش_باثوتيلس_يكسبلود_مسار` | `globmatch.pathutils.explode_path` | دالة |
| `جلوبماتش_باثوتيلس_يكسبلود_مسار_2` | `globmatch.pathutils.iexplode_path` | دالة |
| `جلوبماتش_ترجمة_اربط_ترانسلاتيد` | `globmatch.translation.join_translated` | دالة |
| `جلوبماتش_ترجمة_ترانسلات_جلوب` | `globmatch.translation.translate_glob` | دالة |
| `جلوبماتش_ترجمة_ترانسلات_جلوب_جزء` | `globmatch.translation.translate_glob_part` | دالة |
| `جلوبماتش_جلوب_طابق` | `globmatch.glob_match` | دالة |
| `جلوبماتش_باثوتيلس_سيباراتورس` | `globmatch.pathutils.SEPARATORS` | ثابت |
| `جلوبماتش_ترجمة_سيباراتورس` | `globmatch.translation.SEPARATORS` | ثابت |
