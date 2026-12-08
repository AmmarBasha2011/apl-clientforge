"""مولّد تلقائياً — مكتبة clientforge لـ APL.

مكتبة clientforge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clientforge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLIENTFORGE_FUNCS = {
    "كلينتفورج_اوث_أساس_أساس_اوث": "clientforge.auth.base.BaseAuth",
    "كلينتفورج_اوث_وث_2_كلينت_كريدينتيالس_O_اوث_2_اوث": "clientforge.auth.oauth2.ClientCredentialsOAuth2Auth",
    "كلينتفورج_اوث_وث_2_كلينت_كريدينتيالس_O_اوث_2_اوث_اوث_فلو": "clientforge.auth.oauth2.ClientCredentialsOAuth2Auth.auth_flow",
    "كلينتفورج_باجينات_أساس_أساس_باجيناتور": "clientforge.paginate.base.BasePaginator",
    "كلينتفورج_باجينات_وفسيت_وفسيت_باجيناتور": "clientforge.paginate.offset.OffsetPaginator",
    "كلينتفورج_كلينتس_أساس_أساس_كلينت": "clientforge.clients.base.BaseClient",
    "كلينتفورج_كلينتس_اسينك_اسينك_فورج_كلينت": "clientforge.clients.async_.AsyncForgeClient",
    "كلينتفورج_كلينتس_تزامن_فورج_كلينت": "clientforge.clients.sync.ForgeClient",
    "كلينتفورج_موديلس_ريسولتس_ريسبونس": "clientforge.models.results.Response",
    "كلينتفورج_موديلس_ريسولتس_ريسبونس_إلى_موديل": "clientforge.models.results.Response.to_model",
    "كلينتفورج_موديلس_ريسولتس_ريسبونس_جسون": "clientforge.models.results.Response.json",
    "كلينتفورج_موديلس_ريسولتس_ريسبونس_جلب": "clientforge.models.results.Response.get",
    "كلينتفورج_موديلس_ريسولتس_فورج_موديل": "clientforge.models.results.ForgeModel",
    "كلينتفورج_موديلس_ريسولتس_فورج_موديل_إلى_قاموس": "clientforge.models.results.ForgeModel.to_dict",
    "كلينتفورج_موديلس_ريسولتس_فورج_موديل_جلب": "clientforge.models.results.ForgeModel.get",
    "كلينتفورج_موديلس_ريسولتس_فورج_موديل_فروم_قاموس": "clientforge.models.results.ForgeModel.from_dict",
    "كلينتفورج_موديلس_ريسولتس_فورج_موديل_ميتا": "clientforge.models.results.ForgeModelMeta",
    "كلينتفورج_موديلس_ريسولتس_نتيجة": "clientforge.models.results.Result",
    "كلينتفورج_موديلس_ريسولتس_نتيجة_إلى_قائمة": "clientforge.models.results.Result.to_list",
    "كلينتفورج_موديلس_ريسولتس_نتيجة_سيليكت": "clientforge.models.results.Result.select",
    "كلينتفورج_موديلس_ريسولتس_نتيجة_صفّي": "clientforge.models.results.Result.filter",
    "كلينتفورج_موديلس_ريسولتس_نتيجة_كويري": "clientforge.models.results.Result.query",
    "كلينتفورج_موديلس_ريسولتس_نتيجة_واحد": "clientforge.models.results.Result.one",
    "كلينتفورج_موديلس_فيلدس_شرط": "clientforge.models.fields.Condition",
    "كلينتفورج_موديلس_فيلدس_شرط_وبيراتور": "clientforge.models.fields.ConditionOperator",
    "كلينتفورج_موديلس_فيلدس_شرط_يتيرابل": "clientforge.models.fields.ConditionIterable",
    "كلينتفورج_موديلس_فيلدس_شرط_يتيرابل_يفالوات": "clientforge.models.fields.ConditionIterable.evaluate",
    "كلينتفورج_موديلس_فيلدس_شرط_يفالوات": "clientforge.models.fields.Condition.evaluate",
    "كلينتفورج_موديلس_فيلدس_فيلد": "clientforge.models.fields.Field",
    "كلينتفورج_موديلس_فيلدس_فيلد_طول": "clientforge.models.fields.FieldLength",
    "كلينتفورج_موديلس_فيلدس_فيلد_يتيرابل": "clientforge.models.fields.FieldIterable",
    "كلينتفورج_موديلس_فيلدس_فيلد_يتيرابل_أي": "clientforge.models.fields.FieldIterable.any",
    "كلينتفورج_موديلس_فيلدس_فيلد_يتيرابل_كل": "clientforge.models.fields.FieldIterable.all",
    "كلينتفورج_يكسيبتيونس_API_خطأ": "clientforge.exceptions.APIError",
    "كلينتفورج_يكسيبتيونس_HTTP_ستاتوس_خطأ": "clientforge.exceptions.HTTPStatusError",
    "كلينتفورج_يكسيبتيونس_JSON_مسار_نوت_فاوند_خطأ": "clientforge.exceptions.JSONPathNotFoundError",
    "كلينتفورج_يكسيبتيونس_O_اوث_2_خطأ": "clientforge.exceptions.OAuth2Error",
    "كلينتفورج_يكسيبتيونس_اسينك_نوت_سوبورتيد": "clientforge.exceptions.AsyncNotSupported",
    "كلينتفورج_يكسيبتيونس_اوث_خطأ": "clientforge.exceptions.AuthError",
    "كلينتفورج_يكسيبتيونس_باجيناتيون_خطأ": "clientforge.exceptions.PaginationError",
    "كلينتفورج_يكسيبتيونس_فيلد_خطأ": "clientforge.exceptions.FieldError",
    "كلينتفورج_يكسيبتيونس_موديل_خطأ": "clientforge.exceptions.ModelError",
    "كلينتفورج_يكسيبتيونس_موديل_كويرسيون_خطأ": "clientforge.exceptions.ModelCoercionError",
    "كلينتفورج_يكسيبتيونس_ونكنون_وبيراتور_خطأ": "clientforge.exceptions.UnknownOperatorError",
    "كلينتفورج_يكسيبتيونس_ينفاليد_JSON_ريسبونس": "clientforge.exceptions.InvalidJSONResponse",
}

CLIENTFORGE_CONSTS = {
    "كلينتفورج_باجينات_أساس_TYPE_تشيكينج": "clientforge.paginate.base.TYPE_CHECKING",
    "كلينتفورج_باجينات_وفسيت_TYPE_تشيكينج": "clientforge.paginate.offset.TYPE_CHECKING",
    "كلينتفورج_كلينتس_أساس_TYPE_تشيكينج": "clientforge.clients.base.TYPE_CHECKING",
    "كلينتفورج_موديلس_ريسولتس_TYPE_تشيكينج": "clientforge.models.results.TYPE_CHECKING",
    "كلينتفورج_موديلس_فيلدس_TYPE_تشيكينج": "clientforge.models.fields.TYPE_CHECKING",
}

IMPORT_MODULES = ['clientforge', 'clientforge.auth.base', 'clientforge.auth.oauth2', 'clientforge.clients.async_', 'clientforge.clients.base', 'clientforge.clients.sync', 'clientforge.exceptions', 'clientforge.models.fields', 'clientforge.models.results', 'clientforge.paginate.base', 'clientforge.paginate.offset']
IMPORT_CHECK = r"(?<![\w.])(?:clientforge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLIENTFORGE_HELP = [
    "# clientforge - مكتبة clientforge للغة APL",
]

_CLIENTFORGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clientforge_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLIENTFORGE_CONSTS:
        return CLIENTFORGE_CONSTS[word]
    if word in CLIENTFORGE_FUNCS:
        return CLIENTFORGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLIENTFORGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLIENTFORGE_TOKEN.sub(_clientforge_replace, text)
