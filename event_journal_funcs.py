"""مولّد تلقائياً — مكتبة event_journal لـ APL.

مكتبة event_journal للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية event_journal، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EVENT_JOURNAL_FUNCS = {
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير": "event_journal.database.DatabaseHandler",
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير_أغلق": "event_journal.database.DatabaseHandler.close",
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير_إنشاء_يفينت": "event_journal.database.DatabaseHandler.create_event",
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير_احذف_يفينت": "event_journal.database.DatabaseHandler.delete_event",
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير_تشيك_تابل_يكسيستس": "event_journal.database.DatabaseHandler.check_table_exists",
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير_تيست_كونيكتيون": "event_journal.database.DatabaseHandler.test_connection",
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير_جلب_يفينت": "event_journal.database.DatabaseHandler.get_event",
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير_جلب_يفينتس": "event_journal.database.DatabaseHandler.get_events",
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير_عدد_يفينتس": "event_journal.database.DatabaseHandler.count_events",
    "يفينت_جاورنال_داتاباس_داتاباس_هاندلير_كونيكت": "event_journal.database.DatabaseHandler.connect",
    "يفينت_جاورنال_ستاندالون_أغلق_كونيكتيون": "event_journal.standalone.close_connection",
    "يفينت_جاورنال_ستاندالون_احذف_يفينت": "event_journal.standalone.delete_event",
    "يفينت_جاورنال_ستاندالون_تشيك_تابل_يكسيستس": "event_journal.standalone.check_table_exists",
    "يفينت_جاورنال_ستاندالون_تيست_كونيكتيون": "event_journal.standalone.test_connection",
    "يفينت_جاورنال_ستاندالون_جلب_دب_هاندلير": "event_journal.standalone.get_db_handler",
    "يفينت_جاورنال_ستاندالون_جلب_يفينت": "event_journal.standalone.get_event",
    "يفينت_جاورنال_ستاندالون_جلب_يفينتس": "event_journal.standalone.get_events",
    "يفينت_جاورنال_ستاندالون_سجل_ابي_ريكويست": "event_journal.standalone.log_api_request",
    "يفينت_جاورنال_ستاندالون_سجل_ملف_وبلود": "event_journal.standalone.log_file_upload",
    "يفينت_جاورنال_ستاندالون_سجل_وسير_لوجاوت": "event_journal.standalone.log_user_logout",
    "يفينت_جاورنال_ستاندالون_سجل_وسير_لوجين": "event_journal.standalone.log_user_login",
    "يفينت_جاورنال_ستاندالون_سجل_يفينت": "event_journal.standalone.log_event",
    "يفينت_جاورنال_ستاندالون_عدد_يفينتس": "event_journal.standalone.count_events",
    "يفينت_جاورنال_موديلس_يفينت_جاورنال": "event_journal.models.EventJournal",
    "يفينت_جاورنال_موديلس_يفينت_جاورنال_إلى_قاموس": "event_journal.models.EventJournal.to_dict",
    "يفينت_جاورنال_موديلس_يفينت_جاورنال_جلب_وسير_ديسبلي": "event_journal.models.EventJournal.get_user_display",
    "يفينت_جاورنال_موديلس_يفينت_جاورنال_جلب_يفينت_معلومات_ديسبلي": "event_journal.models.EventJournal.get_event_info_display",
    "يفينت_جاورنال_موديلس_يفينت_جاورنال_سجل_يفينت": "event_journal.models.EventJournal.log_event",
    "يفينت_جاورنال_موديلس_يفينت_جاورنال_فروم_قاموس": "event_journal.models.EventJournal.from_dict",
    "يفينت_جاورنال_وتيلس_جلب_ريكويست_معلومات": "event_journal.utils.get_request_info",
    "يفينت_جاورنال_وتيلس_جلب_كلينت_يب": "event_journal.utils.get_client_ip",
    "يفينت_جاورنال_وتيلس_جلب_وسير_اجينت": "event_journal.utils.get_user_agent",
    "يفينت_جاورنال_وتيلس_سانيتيز_وسير_اجينت": "event_journal.utils.sanitize_user_agent",
    "يفينت_جاورنال_وتيلس_فاليدات_يب_ادريس": "event_journal.utils.validate_ip_address",
    "يفينت_جاورنال_وتيلس_فاليدات_يفينت_نوع": "event_journal.utils.validate_event_type",
    "يفينت_جاورنال_وتيلس_فورمات_يفينت_معلومات": "event_journal.utils.format_event_info",
}

EVENT_JOURNAL_CONSTS = {
}

IMPORT_MODULES = ['event_journal', 'event_journal.database', 'event_journal.models', 'event_journal.standalone', 'event_journal.utils']
IMPORT_CHECK = r"(?<![\w.])(?:event_journal)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EVENT_JOURNAL_HELP = [
    "# event_journal - مكتبة event_journal للغة APL",
]

_EVENT_JOURNAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _event_journal_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EVENT_JOURNAL_CONSTS:
        return EVENT_JOURNAL_CONSTS[word]
    if word in EVENT_JOURNAL_FUNCS:
        return EVENT_JOURNAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EVENT_JOURNAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EVENT_JOURNAL_TOKEN.sub(_event_journal_replace, text)
