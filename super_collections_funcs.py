"""مولّد تلقائياً — مكتبة super_collections لـ APL.

مكتبة super_collections للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية super_collections، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUPER_COLLECTIONS_FUNCS = {
    "سوبير_كوليكتيونس_JSON_ينكودير": "super_collections.JSONEncoder",
    "سوبير_كوليكتيونس_JSON_ينكودير_افتراضي": "super_collections.JSONEncoder.default",
    "سوبير_كوليكتيونس_جسون_ينكود": "super_collections.json_encode",
    "سوبير_كوليكتيونس_جلب_قائمة": "super_collections.get_list",
    "سوبير_كوليكتيونس_جلب_قاموس": "super_collections.get_dict",
    "سوبير_كوليكتيونس_سوبير_شيلف": "super_collections.SuperShelf",
    "سوبير_كوليكتيونس_سوبير_شيلف_ألحق": "super_collections.SuperShelf.append",
    "سوبير_كوليكتيونس_سوبير_شيلف_إلى_جسون": "super_collections.SuperShelf.to_json",
    "سوبير_كوليكتيونس_سوبير_شيلف_إلى_هجسون": "super_collections.SuperShelf.to_hjson",
    "سوبير_كوليكتيونس_سوبير_شيلف_جد": "super_collections.SuperShelf.find",
    "سوبير_كوليكتيونس_سوبير_قائمة": "super_collections.SuperList",
    "سوبير_كوليكتيونس_سوبير_قائمة_إلى_جسون": "super_collections.SuperList.to_json",
    "سوبير_كوليكتيونس_سوبير_قائمة_إلى_هجسون": "super_collections.SuperList.to_hjson",
    "سوبير_كوليكتيونس_سوبير_قائمة_مدّد": "super_collections.SuperList.extend",
    "سوبير_كوليكتيونس_سوبير_قاموس": "super_collections.SuperDict",
    "سوبير_كوليكتيونس_سوبير_قاموس_إلى_جسون": "super_collections.SuperDict.to_json",
    "سوبير_كوليكتيونس_سوبير_قاموس_إلى_هجسون": "super_collections.SuperDict.to_hjson",
    "سوبير_كوليكتيونس_سوبير_قاموس_بروبيرتيس": "super_collections.SuperDict.properties",
    "سوبير_كوليكتيونس_سوبير_قاموس_حدّث": "super_collections.SuperDict.update",
    "سوبير_كوليكتيونس_سوبير_كوليكت": "super_collections.super_collect",
    "سوبير_كوليكتيونس_سوبير_كوليكتيون": "super_collections.SuperCollection",
    "سوبير_كوليكتيونس_سوبير_كوليكتيون_إلى_جسون": "super_collections.SuperCollection.to_json",
    "سوبير_كوليكتيونس_سوبير_كوليكتيون_إلى_هجسون": "super_collections.SuperCollection.to_hjson",
    "سوبير_كوليكتيونس_سوبير_كوليكتيون_كوليكت": "super_collections.SuperCollection.collect",
    "سوبير_كوليكتيونس_شيلف_سيل": "super_collections.shelf.Cell",
    "سوبير_كوليكتيونس_شيلف_شيلف": "super_collections.shelf.Shelf",
    "سوبير_كوليكتيونس_شيلف_شيلف_ألحق": "super_collections.shelf.Shelf.append",
    "سوبير_كوليكتيونس_شيلف_شيلف_اسحب": "super_collections.shelf.Shelf.pop",
    "سوبير_كوليكتيونس_شيلف_شيلف_جلب": "super_collections.shelf.Shelf.get",
    "سوبير_كوليكتيونس_شيلف_شيلف_جلب_فهرس": "super_collections.shelf.Shelf.get_index",
    "سوبير_كوليكتيونس_شيلف_شيلف_جلب_لابيل": "super_collections.shelf.Shelf.get_label",
    "سوبير_كوليكتيونس_شيلف_شيلف_حدّث": "super_collections.shelf.Shelf.update",
    "سوبير_كوليكتيونس_شيلف_شيلف_رينام": "super_collections.shelf.Shelf.rename",
    "سوبير_كوليكتيونس_شيلف_شيلف_سيلس": "super_collections.shelf.Shelf.cells",
    "سوبير_كوليكتيونس_شيلف_شيلف_عناصر": "super_collections.shelf.Shelf.items",
    "سوبير_كوليكتيونس_شيلف_شيلف_فروم_قائمة": "super_collections.shelf.Shelf.from_list",
    "سوبير_كوليكتيونس_شيلف_شيلف_فروم_قاموس": "super_collections.shelf.Shelf.from_dict",
    "سوبير_كوليكتيونس_شيلف_شيلف_قيم": "super_collections.shelf.Shelf.values",
    "سوبير_كوليكتيونس_شيلف_شيلف_لابيلس": "super_collections.shelf.Shelf.labels",
    "سوبير_كوليكتيونس_شيلف_شيلف_مفاتيح": "super_collections.shelf.Shelf.keys",
    "سوبير_كوليكتيونس_هل_يليمينتاري_نوع": "super_collections.is_elementary_type",
    "سوبير_كوليكتيونس_يامل_سوبورت": "super_collections.yaml_support",
}

SUPER_COLLECTIONS_CONSTS = {
}

IMPORT_MODULES = ['super_collections', 'super_collections.shelf']
IMPORT_CHECK = r"(?<![\w.])(?:super_collections)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUPER_COLLECTIONS_HELP = [
    "# super_collections - مكتبة super_collections للغة APL",
]

_SUPER_COLLECTIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _super_collections_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUPER_COLLECTIONS_CONSTS:
        return SUPER_COLLECTIONS_CONSTS[word]
    if word in SUPER_COLLECTIONS_FUNCS:
        return SUPER_COLLECTIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUPER_COLLECTIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUPER_COLLECTIONS_TOKEN.sub(_super_collections_replace, text)
