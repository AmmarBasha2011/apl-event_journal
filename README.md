Last updated: 2026-12-08

# مكتبة event_journal للغة APL

مكتبة event_journal للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `event_journal`.

## التثبيت

```
عمار مكتبة تحميل event_journal
```

أو من داخل مشروعك:

```apl
استورد event_journal
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `event_journal`، فلازم تكون متسطبة:

```
pip install event-journal
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 36، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير` | `event_journal.database.DatabaseHandler` | دالة |
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير_أغلق` | `event_journal.database.DatabaseHandler.close` | دالة |
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير_إنشاء_يفينت` | `event_journal.database.DatabaseHandler.create_event` | دالة |
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير_احذف_يفينت` | `event_journal.database.DatabaseHandler.delete_event` | دالة |
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير_تشيك_تابل_يكسيستس` | `event_journal.database.DatabaseHandler.check_table_exists` | دالة |
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير_تيست_كونيكتيون` | `event_journal.database.DatabaseHandler.test_connection` | دالة |
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير_جلب_يفينت` | `event_journal.database.DatabaseHandler.get_event` | دالة |
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير_جلب_يفينتس` | `event_journal.database.DatabaseHandler.get_events` | دالة |
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير_عدد_يفينتس` | `event_journal.database.DatabaseHandler.count_events` | دالة |
| `يفينت_جاورنال_داتاباس_داتاباس_هاندلير_كونيكت` | `event_journal.database.DatabaseHandler.connect` | دالة |
| `يفينت_جاورنال_ستاندالون_أغلق_كونيكتيون` | `event_journal.standalone.close_connection` | دالة |
| `يفينت_جاورنال_ستاندالون_احذف_يفينت` | `event_journal.standalone.delete_event` | دالة |
| `يفينت_جاورنال_ستاندالون_تشيك_تابل_يكسيستس` | `event_journal.standalone.check_table_exists` | دالة |
| `يفينت_جاورنال_ستاندالون_تيست_كونيكتيون` | `event_journal.standalone.test_connection` | دالة |
| `يفينت_جاورنال_ستاندالون_جلب_دب_هاندلير` | `event_journal.standalone.get_db_handler` | دالة |
| `يفينت_جاورنال_ستاندالون_جلب_يفينت` | `event_journal.standalone.get_event` | دالة |
| `يفينت_جاورنال_ستاندالون_جلب_يفينتس` | `event_journal.standalone.get_events` | دالة |
| `يفينت_جاورنال_ستاندالون_سجل_ابي_ريكويست` | `event_journal.standalone.log_api_request` | دالة |
| `يفينت_جاورنال_ستاندالون_سجل_ملف_وبلود` | `event_journal.standalone.log_file_upload` | دالة |
| `يفينت_جاورنال_ستاندالون_سجل_وسير_لوجاوت` | `event_journal.standalone.log_user_logout` | دالة |
| `يفينت_جاورنال_ستاندالون_سجل_وسير_لوجين` | `event_journal.standalone.log_user_login` | دالة |
| `يفينت_جاورنال_ستاندالون_سجل_يفينت` | `event_journal.standalone.log_event` | دالة |
| `يفينت_جاورنال_ستاندالون_عدد_يفينتس` | `event_journal.standalone.count_events` | دالة |
| `يفينت_جاورنال_موديلس_يفينت_جاورنال` | `event_journal.models.EventJournal` | دالة |
| `يفينت_جاورنال_موديلس_يفينت_جاورنال_إلى_قاموس` | `event_journal.models.EventJournal.to_dict` | دالة |
| `يفينت_جاورنال_موديلس_يفينت_جاورنال_جلب_وسير_ديسبلي` | `event_journal.models.EventJournal.get_user_display` | دالة |
| `يفينت_جاورنال_موديلس_يفينت_جاورنال_جلب_يفينت_معلومات_ديسبلي` | `event_journal.models.EventJournal.get_event_info_display` | دالة |
| `يفينت_جاورنال_موديلس_يفينت_جاورنال_سجل_يفينت` | `event_journal.models.EventJournal.log_event` | دالة |
| `يفينت_جاورنال_موديلس_يفينت_جاورنال_فروم_قاموس` | `event_journal.models.EventJournal.from_dict` | دالة |
| `يفينت_جاورنال_وتيلس_جلب_ريكويست_معلومات` | `event_journal.utils.get_request_info` | دالة |
| `يفينت_جاورنال_وتيلس_جلب_كلينت_يب` | `event_journal.utils.get_client_ip` | دالة |
| `يفينت_جاورنال_وتيلس_جلب_وسير_اجينت` | `event_journal.utils.get_user_agent` | دالة |
| `يفينت_جاورنال_وتيلس_سانيتيز_وسير_اجينت` | `event_journal.utils.sanitize_user_agent` | دالة |
| `يفينت_جاورنال_وتيلس_فاليدات_يب_ادريس` | `event_journal.utils.validate_ip_address` | دالة |
| `يفينت_جاورنال_وتيلس_فاليدات_يفينت_نوع` | `event_journal.utils.validate_event_type` | دالة |
| `يفينت_جاورنال_وتيلس_فورمات_يفينت_معلومات` | `event_journal.utils.format_event_info` | دالة |
