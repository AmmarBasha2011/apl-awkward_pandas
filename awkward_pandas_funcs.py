"""مولّد تلقائياً — مكتبة awkward_pandas لـ APL.

مكتبة awkward_pandas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية awkward_pandas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWKWARD_PANDAS_FUNCS = {
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري": "awkward_pandas.array.AwkwardExtensionArray",
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_أدنى": "awkward_pandas.array.AwkwardExtensionArray.min",
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_أقصى": "awkward_pandas.array.AwkwardExtensionArray.max",
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_انسخ": "awkward_pandas.array.AwkwardExtensionArray.copy",
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_توليست": "awkward_pandas.array.AwkwardExtensionArray.tolist",
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_خذ": "awkward_pandas.array.AwkwardExtensionArray.take",
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_ستد": "awkward_pandas.array.AwkwardExtensionArray.std",
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_متوسط": "awkward_pandas.array.AwkwardExtensionArray.mean",
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_مجموع": "awkward_pandas.array.AwkwardExtensionArray.sum",
    "اوكوارد_بانداس_اري_اوكوارد_يكستينسيون_اري_يسنا": "awkward_pandas.array.AwkwardExtensionArray.isna",
    "اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور": "awkward_pandas.accessor.AwkwardAccessor",
    "اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_إلى_كولومن": "awkward_pandas.accessor.AwkwardAccessor.to_column",
    "اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_إلى_كولومنس": "awkward_pandas.accessor.AwkwardAccessor.to_columns",
    "اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_ابلي": "awkward_pandas.accessor.AwkwardAccessor.apply",
    "اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_ديكود": "awkward_pandas.accessor.AwkwardAccessor.decode",
    "اوكوارد_بانداس_اكسيسور_اوكوارد_اكسيسور_ينكود": "awkward_pandas.accessor.AwkwardAccessor.encode",
    "اوكوارد_بانداس_دتيب_اوكوارد_دتيب": "awkward_pandas.dtype.AwkwardDtype",
    "اوكوارد_بانداس_دتيب_اوكوارد_دتيب_كونستروكت_اري_نوع": "awkward_pandas.dtype.AwkwardDtype.construct_array_type",
    "اوكوارد_بانداس_دتيب_اوكوارد_دتيب_كونستروكت_فروم_نص": "awkward_pandas.dtype.AwkwardDtype.construct_from_string",
    "اوكوارد_بانداس_سترينجس_جلب_فونك": "awkward_pandas.strings.get_func",
    "اوكوارد_بانداس_سترينجس_جلب_قسّم": "awkward_pandas.strings.get_split",
    "اوكوارد_بانداس_سترينجس_دير_نص": "awkward_pandas.strings.dir_str",
    "اوكوارد_بانداس_سترينجس_ديكود": "awkward_pandas.strings.decode",
    "اوكوارد_بانداس_سترينجس_كل_بايتات": "awkward_pandas.strings.all_bytes",
    "اوكوارد_بانداس_سترينجس_كل_سترينجس": "awkward_pandas.strings.all_strings",
    "اوكوارد_بانداس_سترينجس_ينكود": "awkward_pandas.strings.encode",
    "اوكوارد_بانداس_ليب_ميرج": "awkward_pandas.lib.merge",
    "اوكوارد_بانداس_يو_اقرأ_باركويت": "awkward_pandas.io.read_parquet",
    "اوكوارد_بانداس_يو_اقرأ_جسون": "awkward_pandas.io.read_json",
    "اوكوارد_بانداس_يو_فروم_اوكوارد": "awkward_pandas.io.from_awkward",
}

AWKWARD_PANDAS_CONSTS = {
    "اوكوارد_بانداس_اري_TYPE_تشيكينج": "awkward_pandas.array.TYPE_CHECKING",
    "اوكوارد_بانداس_دتيب_TYPE_تشيكينج": "awkward_pandas.dtype.TYPE_CHECKING",
}

IMPORT_MODULES = ['awkward_pandas', 'awkward_pandas.accessor', 'awkward_pandas.array', 'awkward_pandas.dtype', 'awkward_pandas.io', 'awkward_pandas.lib', 'awkward_pandas.strings']
IMPORT_CHECK = r"(?<![\w.])(?:awkward_pandas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWKWARD_PANDAS_HELP = [
    "# awkward_pandas - مكتبة awkward_pandas للغة APL",
]

_AWKWARD_PANDAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _awkward_pandas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWKWARD_PANDAS_CONSTS:
        return AWKWARD_PANDAS_CONSTS[word]
    if word in AWKWARD_PANDAS_FUNCS:
        return AWKWARD_PANDAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWKWARD_PANDAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWKWARD_PANDAS_TOKEN.sub(_awkward_pandas_replace, text)
