Last updated: 2026-12-04

# مكتبة awkward_pandas للغة APL

مكتبة awkward_pandas للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `awkward_pandas`.

## التثبيت

```
عمار مكتبة تحميل awkward_pandas
```

أو من داخل مشروعك:

```apl
استورد awkward_pandas
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `awkward_pandas`، فلازم تكون متسطبة:

```
pip install awkward-pandas
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 30، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري` | `awkward_pandas.array.AwkwardExtensionArray` | دالة |
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_أدنى` | `awkward_pandas.array.AwkwardExtensionArray.min` | دالة |
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_أقصى` | `awkward_pandas.array.AwkwardExtensionArray.max` | دالة |
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_انسخ` | `awkward_pandas.array.AwkwardExtensionArray.copy` | دالة |
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_توليست` | `awkward_pandas.array.AwkwardExtensionArray.tolist` | دالة |
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_خذ` | `awkward_pandas.array.AwkwardExtensionArray.take` | دالة |
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_ستد` | `awkward_pandas.array.AwkwardExtensionArray.std` | دالة |
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_متوسط` | `awkward_pandas.array.AwkwardExtensionArray.mean` | دالة |
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_مجموع` | `awkward_pandas.array.AwkwardExtensionArray.sum` | دالة |
| `اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_يسنا` | `awkward_pandas.array.AwkwardExtensionArray.isna` | دالة |
| `اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور` | `awkward_pandas.accessor.AwkwardAccessor` | دالة |
| `اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_إلى_كولومن` | `awkward_pandas.accessor.AwkwardAccessor.to_column` | دالة |
| `اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_إلى_كولومنس` | `awkward_pandas.accessor.AwkwardAccessor.to_columns` | دالة |
| `اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_ابلي` | `awkward_pandas.accessor.AwkwardAccessor.apply` | دالة |
| `اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_ديكود` | `awkward_pandas.accessor.AwkwardAccessor.decode` | دالة |
| `اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_ينكود` | `awkward_pandas.accessor.AwkwardAccessor.encode` | دالة |
| `اوكوارد_بانداس_دتيب_اوكوارد_دتيب` | `awkward_pandas.dtype.AwkwardDtype` | دالة |
| `اوكوارد_بانداس_دتيب_اوكوارد_دتيب_كونستروكت_اري_نوع` | `awkward_pandas.dtype.AwkwardDtype.construct_array_type` | دالة |
| `اوكوارد_بانداس_دتيب_اوكوارد_دتيب_كونستروكت_فروم_نص` | `awkward_pandas.dtype.AwkwardDtype.construct_from_string` | دالة |
| `اوكوارد_بانداس_سترينجس_جلب_فونك` | `awkward_pandas.strings.get_func` | دالة |
| `اوكوارد_بانداس_سترينجس_جلب_قسّم` | `awkward_pandas.strings.get_split` | دالة |
| `اوكوارد_بانداس_سترينجس_دير_نص` | `awkward_pandas.strings.dir_str` | دالة |
| `اوكوارد_بانداس_سترينجس_ديكود` | `awkward_pandas.strings.decode` | دالة |
| `اوكوارد_بانداس_سترينجس_كل_بايتات` | `awkward_pandas.strings.all_bytes` | دالة |
| `اوكوارد_بانداس_سترينجس_كل_سترينجس` | `awkward_pandas.strings.all_strings` | دالة |
| `اوكوارد_بانداس_سترينجس_ينكود` | `awkward_pandas.strings.encode` | دالة |
| `اوكوارد_بانداس_ليب_ميرج` | `awkward_pandas.lib.merge` | دالة |
| `اوكوارد_بانداس_يو_اقرأ_باركويت` | `awkward_pandas.io.read_parquet` | دالة |
| `اوكوارد_بانداس_يو_اقرأ_جسون` | `awkward_pandas.io.read_json` | دالة |
| `اوكوارد_بانداس_يو_فروم_اوكوارد` | `awkward_pandas.io.from_awkward` | دالة |
| `اوكوارد_بانداس_اري_TYPE_تشيكينج` | `awkward_pandas.array.TYPE_CHECKING` | ثابت |
| `اوكوارد_بانداس_دتيب_TYPE_تشيكينج` | `awkward_pandas.dtype.TYPE_CHECKING` | ثابت |
