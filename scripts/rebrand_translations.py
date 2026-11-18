import os
import re

files_to_update = [
    ('console/translations/ar-ae.yaml', 'ar'),
    ('console/translations/en-us.yaml', 'en'),
    ('customer-portal/translations/ar-ae.yaml', 'ar'),
    ('customer-portal/translations/en-us.yaml', 'en'),
    ('packages/customer-portal/translations/ar-ae.yaml', 'ar'),
    ('packages/customer-portal/translations/en-us.yaml', 'en'),
]

ar_replacements = [
    ('name: Bluewave Shipping', 'name: مسار'),
    ('name: Fleetbase', 'name: مسار'),
    ('أكمل إعداد حساب Fleetbase للمتابعة.', 'أكمل إعداد حساب مسار للمتابعة.'),
    ('هذا الحساب مرتبط بالفعل بمستخدم Fleetbase آخر.', 'هذا الحساب مرتبط بالفعل بمستخدم مسار آخر.'),
    ('Confirm this change to update the login email for your Fleetbase', 'قم بتأكيد هذا التغيير لتحديث بريد تسجيل الدخول لحساب مسار'),
    ('المتابعة باستخدام Fleetbase', 'المتابعة باستخدام مسار'),
    ('يريد {app} الوصول إلى حسابك في Fleetbase', 'يريد {app} الوصول إلى حسابك في مسار'),
    ('من إنتاج Fleetbase', 'من إنتاج مسار'),
    ('أنت تشارك هذا مع {app}، وليس مع Fleetbase.', 'أنت تشارك هذا مع {app}، وليس مع مسار.'),
    ('هذا التطبيق غير مسجّل في Fleetbase أو تم إيقافه.', 'هذا التطبيق غير مسجّل في مسار أو تم إيقافه.'),
    ('التطبيقات التي سجّلت الدخول إليها بحسابك في Fleetbase', 'التطبيقات التي سجّلت الدخول إليها بحسابك في مسار'),
    ('خدمة مسارات Fleetbase', 'خدمة مسارات مسار'),
    ('Fleetbase Cloud', 'Masaar Cloud'),
    ('Fleetbase في سنغافورة', 'مسار'),
    ('توجيه Fleetbase المستضاف', 'توجيه مسار المستضاف'),
    ('Fleetbase is not installed or configured', 'مسار غير مثبت أو مهيأ'),
    ('Fleetbase CLI or application container', 'واجهة أوامر مسار أو حاوية التطبيق'),
]

en_replacements = [
    ('name: Bluewave Shipping', 'name: Masaar'),
    ('name: Fleetbase', 'name: Masaar'),
    ('Fleetbase account', 'Masaar account'),
    ('Fleetbase user', 'Masaar user'),
    ('Continue with Fleetbase', 'Continue with Masaar'),
    ('access your Fleetbase account', 'access your Masaar account'),
    ('Made by Fleetbase', 'Made by Masaar'),
    ('not with Fleetbase', 'not with Masaar'),
    ("registered with Fleetbase", "registered with Masaar"),
    ('Use Fleetbase hosted routing', 'Use Masaar hosted routing'),
    ("Fleetbase's routing service", "Masaar's routing service"),
    ('Fleetbase Cloud', 'Masaar Cloud'),
    ('Fleetbase servers', 'Masaar servers'),
    ('Fleetbase is not installed or configured', 'Masaar is not installed or configured'),
    ('Fleetbase CLI or application container', 'Masaar CLI or application container'),
]

for rel_path, lang in files_to_update:
    if not os.path.exists(rel_path):
        continue
    with open(rel_path, 'r', encoding='utf-8') as f:
        content = f.read()

    repls = ar_replacements if lang == 'ar' else en_replacements
    for old, new in repls:
        content = content.replace(old, new)

    with open(rel_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Successfully updated branding in {rel_path}")
