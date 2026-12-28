"""مولّد تلقائياً — مكتبة rolodex لـ APL.

مكتبة rolodex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rolodex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROLODEX_FUNCS = {
    "مكتبة_توي_يديتور_ماركدون_يديتور": "rolodex.tui_editor.MarkdownEditor",
    "مكتبة_توي_يديتور_ماركدون_يديتور_اكتيون_ساف": "rolodex.tui_editor.MarkdownEditor.action_save",
    "مكتبة_توي_يديتور_ماركدون_يديتور_اكتيون_كويت_يديتور": "rolodex.tui_editor.MarkdownEditor.action_quit_editor",
    "مكتبة_توي_يديتور_ماركدون_يديتور_عند_ماونت": "rolodex.tui_editor.MarkdownEditor.on_mount",
    "مكتبة_توي_يديتور_ماركدون_يديتور_عند_نص_اري_تشانجيد": "rolodex.tui_editor.MarkdownEditor.on_text_area_changed",
    "مكتبة_توي_يديتور_ماركدون_يديتور_كومبوس": "rolodex.tui_editor.MarkdownEditor.compose",
    "مكتبة_داتاباس_أضف_بيرسون": "rolodex.database.add_person",
    "مكتبة_داتاباس_سيرتش_بيوبل": "rolodex.database.search_people",
    "مكتبة_داتاباس_ينيت_دب": "rolodex.database.init_db",
    "مكتبة_دب_حمّل_أدرج": "rolodex.db_load.insert",
    "مكتبة_دب_حمّل_عشوائي_ادريس": "rolodex.db_load.random_address",
    "مكتبة_دب_حمّل_عشوائي_بيرثدي": "rolodex.db_load.random_birthday",
    "مكتبة_دب_حمّل_عشوائي_تيتل": "rolodex.db_load.random_title",
    "مكتبة_دب_حمّل_ماك_اسم": "rolodex.db_load.make_name",
    "مكتبة_دب_حمّل_مين": "rolodex.db_load.main",
    "مكتبة_كلي_احذف_بيرسون": "rolodex.cli.delete_person",
    "مكتبة_كلي_جلب_بيرسون_حسب_يد": "rolodex.cli.get_person_by_id",
    "مكتبة_كلي_حدّث_نوتيس": "rolodex.cli.update_notes",
    "مكتبة_كلي_شو_نوتيس": "rolodex.cli.show_notes",
    "مكتبة_كلي_قائمة_بيوبل": "rolodex.cli.list_people",
    "مكتبة_كلي_مين": "rolodex.cli.main",
    "مكتبة_كلي_يديت_بيرسون": "rolodex.cli.edit_person",
    "مكتبة_كلي_يديت_نوتيس": "rolodex.cli.edit_notes",
    "مكتبة_كلي_يكسبورت_بيانات": "rolodex.cli.export_data",
    "مكتبة_وتيلس_لاونتش_يديتور_ويث_نص": "rolodex.utils.launch_editor_with_text",
}

ROLODEX_CONSTS = {
    "مكتبة_DB_NAME": "rolodex.DB_NAME",
    "مكتبة_توي_يديتور_ماركدون_يديتور_CSS": "rolodex.tui_editor.MarkdownEditor.CSS",
    "مكتبة_داتاباس_DB_NAME": "rolodex.database.DB_NAME",
    "مكتبة_دب_حمّل_DB_NAME": "rolodex.db_load.DB_NAME",
    "مكتبة_كلي_DB_NAME": "rolodex.cli.DB_NAME",
}

IMPORT_MODULES = ['rolodex', 'rolodex.cli', 'rolodex.database', 'rolodex.db_load', 'rolodex.tui_editor', 'rolodex.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rolodex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROLODEX_HELP = [
    "# rolodex - مكتبة rolodex للغة APL",
]

_ROLODEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rolodex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROLODEX_CONSTS:
        return ROLODEX_CONSTS[word]
    if word in ROLODEX_FUNCS:
        return ROLODEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROLODEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROLODEX_TOKEN.sub(_rolodex_replace, text)
