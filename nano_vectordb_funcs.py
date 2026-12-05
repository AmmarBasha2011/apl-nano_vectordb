"""مولّد تلقائياً — مكتبة nano_vectordb لـ APL.

مكتبة nano_vectordb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nano_vectordb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NANO_VECTORDB_FUNCS = {
    "نانو_فيكتوردب_دبس_اري_إلى_بوفير_نص": "nano_vectordb.dbs.array_to_buffer_string",
    "نانو_فيكتوردب_دبس_بوفير_نص_إلى_اري": "nano_vectordb.dbs.buffer_string_to_array",
    "نانو_فيكتوردب_دبس_بيانات": "nano_vectordb.dbs.Data",
    "نانو_فيكتوردب_دبس_بيانات_أساس": "nano_vectordb.dbs.DataBase",
    "نانو_فيكتوردب_دبس_حمّل_ستوراج": "nano_vectordb.dbs.load_storage",
    "نانو_فيكتوردب_دبس_مولتي_تينانت_نانو_VDB": "nano_vectordb.dbs.MultiTenantNanoVDB",
    "نانو_فيكتوردب_دبس_مولتي_تينانت_نانو_VDB_إنشاء_تينانت": "nano_vectordb.dbs.MultiTenantNanoVDB.create_tenant",
    "نانو_فيكتوردب_دبس_مولتي_تينانت_نانو_VDB_احذف_تينانت": "nano_vectordb.dbs.MultiTenantNanoVDB.delete_tenant",
    "نانو_فيكتوردب_دبس_مولتي_تينانت_نانو_VDB_جسونفيل_فروم_يد": "nano_vectordb.dbs.MultiTenantNanoVDB.jsonfile_from_id",
    "نانو_فيكتوردب_دبس_مولتي_تينانت_نانو_VDB_جلب_تينانت": "nano_vectordb.dbs.MultiTenantNanoVDB.get_tenant",
    "نانو_فيكتوردب_دبس_مولتي_تينانت_نانو_VDB_ساف": "nano_vectordb.dbs.MultiTenantNanoVDB.save",
    "نانو_فيكتوردب_دبس_مولتي_تينانت_نانو_VDB_يحتوي_تينانت": "nano_vectordb.dbs.MultiTenantNanoVDB.contain_tenant",
    "نانو_فيكتوردب_دبس_نانو_فيكتور_DB": "nano_vectordb.dbs.NanoVectorDB",
    "نانو_فيكتوردب_دبس_نانو_فيكتور_DB_احذف": "nano_vectordb.dbs.NanoVectorDB.delete",
    "نانو_فيكتوردب_دبس_نانو_فيكتور_DB_بر_بروسيس": "nano_vectordb.dbs.NanoVectorDB.pre_process",
    "نانو_فيكتوردب_دبس_نانو_فيكتور_DB_جلب": "nano_vectordb.dbs.NanoVectorDB.get",
    "نانو_فيكتوردب_دبس_نانو_فيكتور_DB_جلب_اديتيونال_بيانات": "nano_vectordb.dbs.NanoVectorDB.get_additional_data",
    "نانو_فيكتوردب_دبس_نانو_فيكتور_DB_ساف": "nano_vectordb.dbs.NanoVectorDB.save",
    "نانو_فيكتوردب_دبس_نانو_فيكتور_DB_ستور_اديتيونال_بيانات": "nano_vectordb.dbs.NanoVectorDB.store_additional_data",
    "نانو_فيكتوردب_دبس_نانو_فيكتور_DB_كويري": "nano_vectordb.dbs.NanoVectorDB.query",
    "نانو_فيكتوردب_دبس_نانو_فيكتور_DB_وبسيرت": "nano_vectordb.dbs.NanoVectorDB.upsert",
    "نانو_فيكتوردب_دبس_نورماليز": "nano_vectordb.dbs.normalize",
    "نانو_فيكتوردب_دبس_هاش_نداري": "nano_vectordb.dbs.hash_ndarray",
}

NANO_VECTORDB_CONSTS = {
}

IMPORT_MODULES = ['nano_vectordb', 'nano_vectordb.dbs']
IMPORT_CHECK = r"(?<![\w.])(?:nano_vectordb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NANO_VECTORDB_HELP = [
    "# nano_vectordb - مكتبة nano_vectordb للغة APL",
]

_NANO_VECTORDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nano_vectordb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NANO_VECTORDB_CONSTS:
        return NANO_VECTORDB_CONSTS[word]
    if word in NANO_VECTORDB_FUNCS:
        return NANO_VECTORDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NANO_VECTORDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NANO_VECTORDB_TOKEN.sub(_nano_vectordb_replace, text)
