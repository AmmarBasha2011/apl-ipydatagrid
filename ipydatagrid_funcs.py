"""مولّد تلقائياً — مكتبة ipydatagrid لـ APL.

مكتبة ipydatagrid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipydatagrid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYDATAGRID_FUNCS = {
    "يبيداتاجريد_داتاجريد_بيانات_جريد": "ipydatagrid.datagrid.DataGrid",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_امسح_سيليكتيون": "ipydatagrid.datagrid.DataGrid.clear_selection",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_ترانسفورم": "ipydatagrid.datagrid.DataGrid.transform",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_جلب_داتافرام_فهرس": "ipydatagrid.datagrid.DataGrid.get_dataframe_index",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_جلب_سيل_قيمة": "ipydatagrid.datagrid.DataGrid.get_cell_value",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_جلب_سيل_قيمة_حسب_فهرس": "ipydatagrid.datagrid.DataGrid.get_cell_value_by_index",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_جلب_فيسيبل_بيانات": "ipydatagrid.datagrid.DataGrid.get_visible_data",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_جينيرات_بيانات_وبجيكت": "ipydatagrid.datagrid.DataGrid.generate_data_object",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_ريفيرت": "ipydatagrid.datagrid.DataGrid.revert",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_سيليكت": "ipydatagrid.datagrid.DataGrid.select",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_ضبط_رو_قيمة": "ipydatagrid.datagrid.DataGrid.set_row_value",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_ضبط_سيل_قيمة": "ipydatagrid.datagrid.DataGrid.set_cell_value",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_ضبط_سيل_قيمة_حسب_فهرس": "ipydatagrid.datagrid.DataGrid.set_cell_value_by_index",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_عند_سيل_تشانج": "ipydatagrid.datagrid.DataGrid.on_cell_change",
    "يبيداتاجريد_داتاجريد_بيانات_جريد_عند_سيل_كليك": "ipydatagrid.datagrid.DataGrid.on_cell_click",
    "يبيداتاجريد_داتاجريد_ستريمينج_بيانات_جريد": "ipydatagrid.datagrid.StreamingDataGrid",
    "يبيداتاجريد_داتاجريد_ستريمينج_بيانات_جريد_تيك": "ipydatagrid.datagrid.StreamingDataGrid.tick",
    "يبيداتاجريد_داتاجريد_سيليكتيون_مكرر": "ipydatagrid.datagrid.SelectionIterator",
    "يبيداتاجريد_داتاجريد_سيليكتيون_هيلبير": "ipydatagrid.datagrid.SelectionHelper",
    "يبيداتاجريد_داتاجريد_سيليكتيون_هيلبير_كل": "ipydatagrid.datagrid.SelectionHelper.all",
    "يبيداتاجريد_داتاجريد_سيليكتيون_هيلبير_كل_قيم": "ipydatagrid.datagrid.SelectionHelper.all_values",
    "يبيداتاجريد_سيلرينديرير_بار_رينديرير": "ipydatagrid.cellrenderer.BarRenderer",
    "يبيداتاجريد_سيلرينديرير_سيل_رينديرير": "ipydatagrid.cellrenderer.CellRenderer",
    "يبيداتاجريد_سيلرينديرير_فيجا_يكسبر": "ipydatagrid.cellrenderer.VegaExpr",
    "يبيداتاجريد_سيلرينديرير_نص_رينديرير": "ipydatagrid.cellrenderer.TextRenderer",
    "يبيداتاجريد_سيلرينديرير_هتمل_رينديرير": "ipydatagrid.cellrenderer.HtmlRenderer",
    "يبيداتاجريد_سيلرينديرير_هيبيرلينك_رينديرير": "ipydatagrid.cellrenderer.HyperlinkRenderer",
    "يبيداتاجريد_سيلرينديرير_يكسبر": "ipydatagrid.cellrenderer.Expr",
    "يبيداتاجريد_سيلرينديرير_يماج_رينديرير": "ipydatagrid.cellrenderer.ImageRenderer",
}

IPYDATAGRID_CONSTS = {
}

IMPORT_MODULES = ['ipydatagrid', 'ipydatagrid.cellrenderer', 'ipydatagrid.datagrid']
IMPORT_CHECK = r"(?<![\w.])(?:ipydatagrid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYDATAGRID_HELP = [
    "# ipydatagrid - مكتبة ipydatagrid للغة APL",
]

_IPYDATAGRID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipydatagrid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYDATAGRID_CONSTS:
        return IPYDATAGRID_CONSTS[word]
    if word in IPYDATAGRID_FUNCS:
        return IPYDATAGRID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYDATAGRID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYDATAGRID_TOKEN.sub(_ipydatagrid_replace, text)
