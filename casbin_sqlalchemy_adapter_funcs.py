"""مولّد تلقائياً — مكتبة casbin_sqlalchemy_adapter لـ APL.

مكتبة casbin_sqlalchemy_adapter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية casbin_sqlalchemy_adapter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CASBIN_SQLALCHEMY_ADAPTER_FUNCS = {
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_أساس": "casbin_sqlalchemy_adapter.adapter.Base",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير": "casbin_sqlalchemy_adapter.adapter.Adapter",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_أضف_بوليسي": "casbin_sqlalchemy_adapter.adapter.Adapter.add_policy",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_أضف_بوليسيس": "casbin_sqlalchemy_adapter.adapter.Adapter.add_policies",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_احذف_بوليسي": "casbin_sqlalchemy_adapter.adapter.Adapter.remove_policy",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_احذف_بوليسيس": "casbin_sqlalchemy_adapter.adapter.Adapter.remove_policies",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_احذف_فيلتيريد_بوليسي": "casbin_sqlalchemy_adapter.adapter.Adapter.remove_filtered_policy",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_حدّث_بوليسي": "casbin_sqlalchemy_adapter.adapter.Adapter.update_policy",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_حدّث_بوليسيس": "casbin_sqlalchemy_adapter.adapter.Adapter.update_policies",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_حدّث_فيلتيريد_بوليسيس": "casbin_sqlalchemy_adapter.adapter.Adapter.update_filtered_policies",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_حمّل_بوليسي": "casbin_sqlalchemy_adapter.adapter.Adapter.load_policy",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_حمّل_فيلتيريد_بوليسي": "casbin_sqlalchemy_adapter.adapter.Adapter.load_filtered_policy",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_ساف_بوليسي": "casbin_sqlalchemy_adapter.adapter.Adapter.save_policy",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_صفّي_كويري": "casbin_sqlalchemy_adapter.adapter.Adapter.filter_query",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_ادابتير_هل_فيلتيريد": "casbin_sqlalchemy_adapter.adapter.Adapter.is_filtered",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_صفّي": "casbin_sqlalchemy_adapter.adapter.Filter",
    "كاسبين_سقلالتشيمي_ادابتير_ادابتير_كاسبين_رول": "casbin_sqlalchemy_adapter.adapter.CasbinRule",
}

CASBIN_SQLALCHEMY_ADAPTER_CONSTS = {
}

IMPORT_MODULES = ['casbin_sqlalchemy_adapter', 'casbin_sqlalchemy_adapter.adapter']
IMPORT_CHECK = r"(?<![\w.])(?:casbin_sqlalchemy_adapter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CASBIN_SQLALCHEMY_ADAPTER_HELP = [
    "# casbin_sqlalchemy_adapter - مكتبة casbin_sqlalchemy_adapter للغة APL",
]

_CASBIN_SQLALCHEMY_ADAPTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _casbin_sqlalchemy_adapter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CASBIN_SQLALCHEMY_ADAPTER_CONSTS:
        return CASBIN_SQLALCHEMY_ADAPTER_CONSTS[word]
    if word in CASBIN_SQLALCHEMY_ADAPTER_FUNCS:
        return CASBIN_SQLALCHEMY_ADAPTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CASBIN_SQLALCHEMY_ADAPTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CASBIN_SQLALCHEMY_ADAPTER_TOKEN.sub(_casbin_sqlalchemy_adapter_replace, text)
