# -*- coding: utf-8 -*-
import yaml

def deep_merge(target, source):
    for key, value in source.items():
        if isinstance(value, dict) and key in target and isinstance(target[key], dict):
            deep_merge(target[key], value)
        else:
            target[key] = value

missing_ar = {
    "auth": {
        "two-fa": {
            "verify-code": {
                "authenticator-subtitle": "أدخل الرمز المكون من 6 أرقام المعروض في تطبيق المصادقة الخاص بك لهذا الحساب.",
                "authenticator-title": "افتح تطبيق المصادقة الخاص بك",
                "recovery-code-subtitle": "استخدم أحد رموز الاسترداد التي حفظتها عند إعداد تطبيق المصادقة. يعمل كل رمز لمرة واحدة فقط.",
                "recovery-code-title": "أدخل رمز الاسترداد",
                "send-code-instead": "أرسل لي رمزاً بدلاً من ذلك",
                "too-many-attempts-notification": "محاولات غير صحيحة كثيرة جداً. يرجى تسجيل الدخول مرة أخرى.",
                "use-authenticator-code": "استخدم تطبيق المصادقة الخاص بك",
                "use-recovery-code": "استخدم رمز الاسترداد"
            }
        },
        "verify-contact": {
            "continue-button": "متابعة",
            "email-message": "تأكيد أن عنوان البريد الإلكتروني هذا يخصك.",
            "email-title": "التحقق من عنوان بريدك الإلكتروني",
            "email-verified": "تم التحقق من عنوان بريدك الإلكتروني.",
            "form": {
                "back-button": "رجوع",
                "code": {
                    "help-text": "رمز التحقق المرسل إلى بريدك الإلكتروني أو في رسالة نصية.",
                    "label": "رمز التحقق"
                },
                "submit-button": "تحقق"
            },
            "invalid-link": "رابط التحقق هذا غير صالح أو انتهت صلاحيته.",
            "phone-message": "تأكيد أن رقم الهاتف هذا يخصك.",
            "phone-title": "التحقق من رقم هاتفك",
            "phone-verified": "تم التحقق من رقم هاتفك."
        }
    },
    "common": {
        "activity": "النشاط",
        "authentication": "المصادقة",
        "changelog": "سجل التغييرات",
        "close-and-save": "إغلاق وحفظ",
        "date-of-birth": "تاريخ الميلاد",
        "filter-by-field": "تصفية حسب {field}",
        "organization": "المؤسسة",
        "phone": "الهاتف",
        "reload": "إعادة تحميل",
        "resource-actions": "إجراءات {resource}",
        "resource-location": "موقع {resource}",
        "timezone": "المنطقة الزمنية",
        "two-factor": "المصادقة الثنائية",
        "your-profile": "ملفك الشخصي"
    },
    "component": {
        "dashboard": {
            "create-to-customize-hint": "أنشئ لوحة معلومات لتخصيص الأدوات."
        }
    },
    "console": {
        "admin": {
            "menu": {
                "platform-api-token": "رمز API للمنصة"
            },
            "platform-api-token": {
                "configured": "تم الضبط",
                "copied": "تم نسخ رمز API للمنصة إلى الحافظة.",
                "description": "إدارة رمز API للمنصة المستخدم من قبل عمليات الدمج الموثوقة للوصول إلى نقاط نهاية المنصة المحمية مثل دليل المؤسسة.",
                "generate-token": "توليد الرمز",
                "generated": "تم توليد رمز API للمنصة.",
                "last-rotated": "آخر تدوير",
                "last-used": "آخر استخدام",
                "loading": "جارٍ تحميل حالة رمز API للمنصة...",
                "never": "أبداً",
                "not-configured": "غير مضبوط",
                "one-time-warning": "انسخ هذا الرمز الآن. لن يتم عرضه مرة أخرى.",
                "revoke-confirm-title": "إلغاء رمز API للمنصة؟",
                "revoke-token": "إلغاء الرمز",
                "revoke-warning": "يؤدي الإلغاء إلى تعطيل وصول رمز المنصة إلى نقاط نهاية المنصة المحمية.",
                "revoked": "تم إلغاء رمز API للمنصة.",
                "rotate-confirm-title": "تدوير رمز API للمنصة؟",
                "rotate-token": "تدوير الرمز",
                "rotate-warning": "يؤدي تدوير هذا الرمز إلى إبطال عمليات الدمج التي تستخدم الرمز السابق على الفور.",
                "rotated": "تم تدوير رمز API للمنصة.",
                "status": "الحالة",
                "title": "رمز API للمنصة"
            }
        }
    },
    "dashboard-widget-panel": {
        "add": "إضافة",
        "add-another": "إضافة آخر",
        "badge-default": "افتراضي",
        "filter-widgets": "البحث في الأدوات…",
        "no-widgets-match": "لا توجد أدوات تطابق فلاتر البحث.",
        "tab-added": "على لوحة المعلومات",
        "tab-all": "الكل",
        "tab-default": "موصى به"
    },
    "modals": {
        "set-password": {
            "confirm-password": "تأكيد كلمة المرور",
            "help-text": "أدخل كلمة مرور مكونة من 6 أحرف على الأقل للمتابعة.",
            "message": "تم إنشاء حسابك من خلال دعوة ولا يحتوي على كلمة مرور بعد. قم بتعيين واحدة الآن لإكمال تأمين حسابك.",
            "new-password": "كلمة المرور الجديدة"
        }
    },
    "onboard": {
        "index": {
            "hosted-routing-help-text": "المسافات على الطرق، وأوقات الوصول المتوقعة، ومسارات الخريطة من خدمة مسارات Fleetbase، مجاناً: 500 مسار يومياً، و2,500 بمجرد تأكيد البريد الإلكتروني الذي نرسله إليك. يؤدي هذا إلى تسجيل نسختك مع Fleetbase Cloud باستخدام بريدك الإلكتروني وعنوان هذه النسخة، وإرسال إحداثيات المسار إلى خوادم Fleetbase في سنغافورة عند حساب المسارات. لا يتم تسجيل الإحداثيات. يمكنك إيقاف تشغيله أو استخدام الخادم الخاص بك لاحقاً في المسؤول ← Fleet-Ops ← التوجيه.",
            "hosted-routing-label": "استخدام توجيه Fleetbase المستضاف (مجاني)"
        }
    },
    "resource": {
        "country": "الدولة"
    }
}

console_ar_path = 'console/translations/ar-ae.yaml'
with open(console_ar_path, 'r', encoding='utf-8') as f:
    existing_ar = yaml.safe_load(f) or {}

deep_merge(existing_ar, missing_ar)

with open(console_ar_path, 'w', encoding='utf-8') as f:
    yaml.dump(existing_ar, f, allow_unicode=True, default_flow_style=False, sort_keys=False)

print(f"Successfully patched {console_ar_path}")
