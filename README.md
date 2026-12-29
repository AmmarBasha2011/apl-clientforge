Last updated: 2026-12-08

# مكتبة clientforge للغة APL

مكتبة clientforge للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `clientforge`.

## التثبيت

```
عمار مكتبة تحميل clientforge
```

أو من داخل مشروعك:

```apl
استورد clientforge
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `clientforge`، فلازم تكون متسطبة:

```
pip install clientforge
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 45، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلينتفورج_اوث_أساس_أساس_اوث` | `clientforge.auth.base.BaseAuth` | دالة |
| `كلينتفورج_اوث_وث_2_كلينت_كريدينتيالس_O_اوث_2_اوث` | `clientforge.auth.oauth2.ClientCredentialsOAuth2Auth` | دالة |
| `كلينتفورج_اوث_وث_2_كلينت_كريدينتيالس_O_اوث_2_اوث_اوث_فلو` | `clientforge.auth.oauth2.ClientCredentialsOAuth2Auth.auth_flow` | دالة |
| `كلينتفورج_باجينات_أساس_أساس_باجيناتور` | `clientforge.paginate.base.BasePaginator` | دالة |
| `كلينتفورج_باجينات_وفسيت_وفسيت_باجيناتور` | `clientforge.paginate.offset.OffsetPaginator` | دالة |
| `كلينتفورج_كلينتس_أساس_أساس_كلينت` | `clientforge.clients.base.BaseClient` | دالة |
| `كلينتفورج_كلينتس_اسينك_اسينك_فورج_كلينت` | `clientforge.clients.async_.AsyncForgeClient` | دالة |
| `كلينتفورج_كلينتس_تزامن_فورج_كلينت` | `clientforge.clients.sync.ForgeClient` | دالة |
| `كلينتفورج_موديلس_ريسولتس_ريسبونس` | `clientforge.models.results.Response` | دالة |
| `كلينتفورج_موديلس_ريسولتس_ريسبونس_إلى_موديل` | `clientforge.models.results.Response.to_model` | دالة |
| `كلينتفورج_موديلس_ريسولتس_ريسبونس_جسون` | `clientforge.models.results.Response.json` | دالة |
| `كلينتفورج_موديلس_ريسولتس_ريسبونس_جلب` | `clientforge.models.results.Response.get` | دالة |
| `كلينتفورج_موديلس_ريسولتس_فورج_موديل` | `clientforge.models.results.ForgeModel` | دالة |
| `كلينتفورج_موديلس_ريسولتس_فورج_موديل_إلى_قاموس` | `clientforge.models.results.ForgeModel.to_dict` | دالة |
| `كلينتفورج_موديلس_ريسولتس_فورج_موديل_جلب` | `clientforge.models.results.ForgeModel.get` | دالة |
| `كلينتفورج_موديلس_ريسولتس_فورج_موديل_فروم_قاموس` | `clientforge.models.results.ForgeModel.from_dict` | دالة |
| `كلينتفورج_موديلس_ريسولتس_فورج_موديل_ميتا` | `clientforge.models.results.ForgeModelMeta` | دالة |
| `كلينتفورج_موديلس_ريسولتس_نتيجة` | `clientforge.models.results.Result` | دالة |
| `كلينتفورج_موديلس_ريسولتس_نتيجة_إلى_قائمة` | `clientforge.models.results.Result.to_list` | دالة |
| `كلينتفورج_موديلس_ريسولتس_نتيجة_سيليكت` | `clientforge.models.results.Result.select` | دالة |
| `كلينتفورج_موديلس_ريسولتس_نتيجة_صفّي` | `clientforge.models.results.Result.filter` | دالة |
| `كلينتفورج_موديلس_ريسولتس_نتيجة_كويري` | `clientforge.models.results.Result.query` | دالة |
| `كلينتفورج_موديلس_ريسولتس_نتيجة_واحد` | `clientforge.models.results.Result.one` | دالة |
| `كلينتفورج_موديلس_فيلدس_شرط` | `clientforge.models.fields.Condition` | دالة |
| `كلينتفورج_موديلس_فيلدس_شرط_وبيراتور` | `clientforge.models.fields.ConditionOperator` | دالة |
| `كلينتفورج_موديلس_فيلدس_شرط_يتيرابل` | `clientforge.models.fields.ConditionIterable` | دالة |
| `كلينتفورج_موديلس_فيلدس_شرط_يتيرابل_يفالوات` | `clientforge.models.fields.ConditionIterable.evaluate` | دالة |
| `كلينتفورج_موديلس_فيلدس_شرط_يفالوات` | `clientforge.models.fields.Condition.evaluate` | دالة |
| `كلينتفورج_موديلس_فيلدس_فيلد` | `clientforge.models.fields.Field` | دالة |
| `كلينتفورج_موديلس_فيلدس_فيلد_طول` | `clientforge.models.fields.FieldLength` | دالة |
| `كلينتفورج_موديلس_فيلدس_فيلد_يتيرابل` | `clientforge.models.fields.FieldIterable` | دالة |
| `كلينتفورج_موديلس_فيلدس_فيلد_يتيرابل_أي` | `clientforge.models.fields.FieldIterable.any` | دالة |
| `كلينتفورج_موديلس_فيلدس_فيلد_يتيرابل_كل` | `clientforge.models.fields.FieldIterable.all` | دالة |
| `كلينتفورج_يكسيبتيونس_API_خطأ` | `clientforge.exceptions.APIError` | دالة |
| `كلينتفورج_يكسيبتيونس_HTTP_ستاتوس_خطأ` | `clientforge.exceptions.HTTPStatusError` | دالة |
| `كلينتفورج_يكسيبتيونس_JSON_مسار_نوت_فاوند_خطأ` | `clientforge.exceptions.JSONPathNotFoundError` | دالة |
| `كلينتفورج_يكسيبتيونس_O_اوث_2_خطأ` | `clientforge.exceptions.OAuth2Error` | دالة |
| `كلينتفورج_يكسيبتيونس_اسينك_نوت_سوبورتيد` | `clientforge.exceptions.AsyncNotSupported` | دالة |
| `كلينتفورج_يكسيبتيونس_اوث_خطأ` | `clientforge.exceptions.AuthError` | دالة |
| `كلينتفورج_يكسيبتيونس_باجيناتيون_خطأ` | `clientforge.exceptions.PaginationError` | دالة |
| `كلينتفورج_يكسيبتيونس_فيلد_خطأ` | `clientforge.exceptions.FieldError` | دالة |
| `كلينتفورج_يكسيبتيونس_موديل_خطأ` | `clientforge.exceptions.ModelError` | دالة |
| `كلينتفورج_يكسيبتيونس_موديل_كويرسيون_خطأ` | `clientforge.exceptions.ModelCoercionError` | دالة |
| `كلينتفورج_يكسيبتيونس_ونكنون_وبيراتور_خطأ` | `clientforge.exceptions.UnknownOperatorError` | دالة |
| `كلينتفورج_يكسيبتيونس_ينفاليد_JSON_ريسبونس` | `clientforge.exceptions.InvalidJSONResponse` | دالة |
| `كلينتفورج_باجينات_أساس_TYPE_تشيكينج` | `clientforge.paginate.base.TYPE_CHECKING` | ثابت |
| `كلينتفورج_باجينات_وفسيت_TYPE_تشيكينج` | `clientforge.paginate.offset.TYPE_CHECKING` | ثابت |
| `كلينتفورج_كلينتس_أساس_TYPE_تشيكينج` | `clientforge.clients.base.TYPE_CHECKING` | ثابت |
| `كلينتفورج_موديلس_ريسولتس_TYPE_تشيكينج` | `clientforge.models.results.TYPE_CHECKING` | ثابت |
| `كلينتفورج_موديلس_فيلدس_TYPE_تشيكينج` | `clientforge.models.fields.TYPE_CHECKING` | ثابت |
