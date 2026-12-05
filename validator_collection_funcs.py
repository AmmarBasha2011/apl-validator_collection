"""مولّد تلقائياً — مكتبة validator_collection لـ APL.

مكتبة validator_collection للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية validator_collection، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VALIDATOR_COLLECTION_FUNCS = {
    "فاليداتور_كوليكتيون_تشيكيرس_ار_ديكتس_يكويفالينت": "validator_collection.checkers.are_dicts_equivalent",
    "فاليداتور_كوليكتيون_تشيكيرس_ار_يكويفالينت": "validator_collection.checkers.are_equivalent",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_باثليك": "validator_collection.checkers.is_pathlike",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_بايتات_IO": "validator_collection.checkers.is_bytesIO",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_بيتوين": "validator_collection.checkers.is_between",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_تاريخ": "validator_collection.checkers.is_date",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_تاريخ_ووقت": "validator_collection.checkers.is_datetime",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_تيميزون": "validator_collection.checkers.is_timezone",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_جسون": "validator_collection.checkers.is_json",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_دومين": "validator_collection.checkers.is_domain",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_ديريكتوري": "validator_collection.checkers.is_directory",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_ديسيمال": "validator_collection.checkers.is_decimal",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_ريدابل": "validator_collection.checkers.is_readable",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_عشري": "validator_collection.checkers.is_float",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_عند_فيليسيستيم": "validator_collection.checkers.is_on_filesystem",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_فاريابل_اسم": "validator_collection.checkers.is_variable_name",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_فراكتيون": "validator_collection.checkers.is_fraction",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_فرق_زمني": "validator_collection.checkers.is_timedelta",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_قاموس": "validator_collection.checkers.is_dict",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_كالابل": "validator_collection.checkers.is_callable",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_لاشيء": "validator_collection.checkers.is_none",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_ماك_ادريس": "validator_collection.checkers.is_mac_address",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_ملف": "validator_collection.checkers.is_file",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_ميميتيب": "validator_collection.checkers.is_mimetype",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_نص": "validator_collection.checkers.is_string",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_نص_IO": "validator_collection.checkers.is_stringIO",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_نوت_يمبتي": "validator_collection.checkers.is_not_empty",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_نوع": "validator_collection.checkers.is_type",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_نوميريك": "validator_collection.checkers.is_numeric",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_ورل": "validator_collection.checkers.is_url",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_وريتيبل": "validator_collection.checkers.is_writeable",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_وقت": "validator_collection.checkers.is_time",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_ويد": "validator_collection.checkers.is_uuid",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_يب_ادريس": "validator_collection.checkers.is_ip_address",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_يبف_4": "validator_collection.checkers.is_ipv4",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_يبف_6": "validator_collection.checkers.is_ipv6",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_يتيرابل": "validator_collection.checkers.is_iterable",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_يكسيكوتابل": "validator_collection.checkers.is_executable",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_يميل": "validator_collection.checkers.is_email",
    "فاليداتور_كوليكتيون_تشيكيرس_هل_ينتيجير": "validator_collection.checkers.is_integer",
    "فاليداتور_كوليكتيون_تشيكيرس_يملك_طول": "validator_collection.checkers.has_length",
    "فاليداتور_كوليكتيون_فاليداتورس_بايتات_IO": "validator_collection.validators.bytesIO",
    "فاليداتور_كوليكتيون_فاليداتورس_تاريخ": "validator_collection.validators.date",
    "فاليداتور_كوليكتيون_فاليداتورس_تاريخ_ووقت": "validator_collection.validators.datetime",
    "فاليداتور_كوليكتيون_فاليداتورس_تيميزون": "validator_collection.validators.timezone",
    "فاليداتور_كوليكتيون_فاليداتورس_جسون": "validator_collection.validators.json",
    "فاليداتور_كوليكتيون_فاليداتورس_دومين": "validator_collection.validators.domain",
    "فاليداتور_كوليكتيون_فاليداتورس_ديريكتوري_يكسيستس": "validator_collection.validators.directory_exists",
    "فاليداتور_كوليكتيون_فاليداتورس_ديسيمال": "validator_collection.validators.decimal",
    "فاليداتور_كوليكتيون_فاليداتورس_ريدابل": "validator_collection.validators.readable",
    "فاليداتور_كوليكتيون_فاليداتورس_عشري": "validator_collection.validators.float",
    "فاليداتور_كوليكتيون_فاليداتورس_فاريابل_اسم": "validator_collection.validators.variable_name",
    "فاليداتور_كوليكتيون_فاليداتورس_فراكتيون": "validator_collection.validators.fraction",
    "فاليداتور_كوليكتيون_فاليداتورس_فرق_زمني": "validator_collection.validators.timedelta",
    "فاليداتور_كوليكتيون_فاليداتورس_قاموس": "validator_collection.validators.dict",
    "فاليداتور_كوليكتيون_فاليداتورس_لاشيء": "validator_collection.validators.none",
    "فاليداتور_كوليكتيون_فاليداتورس_ماك_ادريس": "validator_collection.validators.mac_address",
    "فاليداتور_كوليكتيون_فاليداتورس_مسار": "validator_collection.validators.path",
    "فاليداتور_كوليكتيون_فاليداتورس_مسار_يكسيستس": "validator_collection.validators.path_exists",
    "فاليداتور_كوليكتيون_فاليداتورس_ملف_يكسيستس": "validator_collection.validators.file_exists",
    "فاليداتور_كوليكتيون_فاليداتورس_ميميتيب": "validator_collection.validators.mimetype",
    "فاليداتور_كوليكتيون_فاليداتورس_نص": "validator_collection.validators.string",
    "فاليداتور_كوليكتيون_فاليداتورس_نص_IO": "validator_collection.validators.stringIO",
    "فاليداتور_كوليكتيون_فاليداتورس_نوت_يمبتي": "validator_collection.validators.not_empty",
    "فاليداتور_كوليكتيون_فاليداتورس_نوميريك": "validator_collection.validators.numeric",
    "فاليداتور_كوليكتيون_فاليداتورس_ورل": "validator_collection.validators.url",
    "فاليداتور_كوليكتيون_فاليداتورس_وريتيبل": "validator_collection.validators.writeable",
    "فاليداتور_كوليكتيون_فاليداتورس_وقت": "validator_collection.validators.time",
    "فاليداتور_كوليكتيون_فاليداتورس_ويد": "validator_collection.validators.uuid",
    "فاليداتور_كوليكتيون_فاليداتورس_يب_ادريس": "validator_collection.validators.ip_address",
    "فاليداتور_كوليكتيون_فاليداتورس_يبف_4": "validator_collection.validators.ipv4",
    "فاليداتور_كوليكتيون_فاليداتورس_يبف_6": "validator_collection.validators.ipv6",
    "فاليداتور_كوليكتيون_فاليداتورس_يتيرابل": "validator_collection.validators.iterable",
    "فاليداتور_كوليكتيون_فاليداتورس_يكسيكوتابل": "validator_collection.validators.executable",
    "فاليداتور_كوليكتيون_فاليداتورس_يميل": "validator_collection.validators.email",
    "فاليداتور_كوليكتيون_فاليداتورس_ينتيجير": "validator_collection.validators.integer",
    "فاليداتور_كوليكتيون_يرورس_JSON_فاليداتيون_خطأ": "validator_collection.errors.JSONValidationError",
    "فاليداتور_كوليكتيون_يرورس_UTC_وفسيت_خطأ": "validator_collection.errors.UTCOffsetError",
    "فاليداتور_كوليكتيون_يرورس_بوسيتيف_وفسيت_ميسماتش_خطأ": "validator_collection.errors.PositiveOffsetMismatchError",
    "فاليداتور_كوليكتيون_يرورس_سلاش_ين_دومين_خطأ": "validator_collection.errors.SlashInDomainError",
    "فاليداتور_كوليكتيون_يرورس_عند_ين_دومين_خطأ": "validator_collection.errors.AtInDomainError",
    "فاليداتور_كوليكتيون_يرورس_فاليداتور_وساج_خطأ": "validator_collection.errors.ValidatorUsageError",
    "فاليداتور_كوليكتيون_يرورس_كانوت_كويرك_خطأ": "validator_collection.errors.CannotCoerceError",
    "فاليداتور_كوليكتيون_يرورس_كولون_ين_دومين_خطأ": "validator_collection.errors.ColonInDomainError",
    "فاليداتور_كوليكتيون_يرورس_كويرسيون_فونكتيون_خطأ": "validator_collection.errors.CoercionFunctionError",
    "فاليداتور_كوليكتيون_يرورس_كويرسيون_فونكتيون_يمبتي_خطأ": "validator_collection.errors.CoercionFunctionEmptyError",
    "فاليداتور_كوليكتيون_يرورس_ماكسيموم_طول_خطأ": "validator_collection.errors.MaximumLengthError",
    "فاليداتور_كوليكتيون_يرورس_ماكسيموم_قيمة_خطأ": "validator_collection.errors.MaximumValueError",
    "فاليداتور_كوليكتيون_يرورس_مسار_يكسيستس_خطأ": "validator_collection.errors.PathExistsError",
    "فاليداتور_كوليكتيون_يرورس_مينيموم_طول_خطأ": "validator_collection.errors.MinimumLengthError",
    "فاليداتور_كوليكتيون_يرورس_مينيموم_قيمة_خطأ": "validator_collection.errors.MinimumValueError",
    "فاليداتور_كوليكتيون_يرورس_نوت_A_ديريكتوري_خطأ": "validator_collection.errors.NotADirectoryError",
    "فاليداتور_كوليكتيون_يرورس_نوت_A_قاموس_خطأ": "validator_collection.errors.NotADictError",
    "فاليداتور_كوليكتيون_يرورس_نوت_A_ملف_خطأ": "validator_collection.errors.NotAFileError",
    "فاليداتور_كوليكتيون_يرورس_نوت_JSON_خطأ": "validator_collection.errors.NotJSONError",
    "فاليداتور_كوليكتيون_يرورس_نوت_JSON_ستشيما_خطأ": "validator_collection.errors.NotJSONSchemaError",
    "فاليداتور_كوليكتيون_يرورس_نوت_ان_يتيرابل_خطأ": "validator_collection.errors.NotAnIterableError",
    "فاليداتور_كوليكتيون_يرورس_نوت_ان_ينتيجير_خطأ": "validator_collection.errors.NotAnIntegerError",
    "فاليداتور_كوليكتيون_يرورس_نوت_باثليك_خطأ": "validator_collection.errors.NotPathlikeError",
    "فاليداتور_كوليكتيون_يرورس_نوت_بايتات_IO_خطأ": "validator_collection.errors.NotBytesIOError",
    "فاليداتور_كوليكتيون_يرورس_نوت_ريدابل_خطأ": "validator_collection.errors.NotReadableError",
    "فاليداتور_كوليكتيون_يرورس_نوت_كالابل_خطأ": "validator_collection.errors.NotCallableError",
    "فاليداتور_كوليكتيون_يرورس_نوت_لاشيء_خطأ": "validator_collection.errors.NotNoneError",
    "فاليداتور_كوليكتيون_يرورس_نوت_نص_IO_خطأ": "validator_collection.errors.NotStringIOError",
    "فاليداتور_كوليكتيون_يرورس_نوت_وريتيبل_خطأ": "validator_collection.errors.NotWriteableError",
    "فاليداتور_كوليكتيون_يرورس_نوت_يكسيكوتابل_خطأ": "validator_collection.errors.NotExecutableError",
    "فاليداتور_كوليكتيون_يرورس_نيجاتيف_وفسيت_ميسماتش_خطأ": "validator_collection.errors.NegativeOffsetMismatchError",
    "فاليداتور_كوليكتيون_يرورس_وهيتيسباك_ين_دومين_خطأ": "validator_collection.errors.WhitespaceInDomainError",
    "فاليداتور_كوليكتيون_يرورس_يتيراتيون_فيليد_خطأ": "validator_collection.errors.IterationFailedError",
    "فاليداتور_كوليكتيون_يرورس_يمبتي_قيمة_خطأ": "validator_collection.errors.EmptyValueError",
    "فاليداتور_كوليكتيون_يرورس_ينفاليد_IP_ادريس_خطأ": "validator_collection.errors.InvalidIPAddressError",
    "فاليداتور_كوليكتيون_يرورس_ينفاليد_MAC_ادريس_خطأ": "validator_collection.errors.InvalidMACAddressError",
    "فاليداتور_كوليكتيون_يرورس_ينفاليد_URL_خطأ": "validator_collection.errors.InvalidURLError",
    "فاليداتور_كوليكتيون_يرورس_ينفاليد_دومين_خطأ": "validator_collection.errors.InvalidDomainError",
    "فاليداتور_كوليكتيون_يرورس_ينفاليد_فاريابل_اسم_خطأ": "validator_collection.errors.InvalidVariableNameError",
    "فاليداتور_كوليكتيون_يرورس_ينفاليد_ميم_نوع_خطأ": "validator_collection.errors.InvalidMimeTypeError",
    "فاليداتور_كوليكتيون_يرورس_ينفاليد_يميل_خطأ": "validator_collection.errors.InvalidEmailError",
}

VALIDATOR_COLLECTION_CONSTS = {
    "فاليداتور_كوليكتيون_فاليداتورس_بوسيتيف_ينفينيتي": "validator_collection.validators.POSITIVE_INFINITY",
    "فاليداتور_كوليكتيون_فاليداتورس_نيجاتيف_ينفينيتي": "validator_collection.validators.NEGATIVE_INFINITY",
}

IMPORT_MODULES = ['validator_collection', 'validator_collection.checkers', 'validator_collection.errors', 'validator_collection.validators']
IMPORT_CHECK = r"(?<![\w.])(?:validator_collection)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VALIDATOR_COLLECTION_HELP = [
    "# validator_collection - مكتبة validator_collection للغة APL",
]

_VALIDATOR_COLLECTION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _validator_collection_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VALIDATOR_COLLECTION_CONSTS:
        return VALIDATOR_COLLECTION_CONSTS[word]
    if word in VALIDATOR_COLLECTION_FUNCS:
        return VALIDATOR_COLLECTION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VALIDATOR_COLLECTION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VALIDATOR_COLLECTION_TOKEN.sub(_validator_collection_replace, text)
