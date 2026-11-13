# -*- coding: utf-8 -*-
import yaml
import os

ar_portal = {
    "customer-portal": {
        "extension-name": "بوابة العملاء"
    },
    "auth": {
        "login": {
            "title": "تسجيل دخول العميل",
            "back-to-console": "العودة إلى لوحة التحكم",
            "create-account": "إنشاء حساب عميل"
        },
        "register": {
            "title": "إنشاء حساب عميل",
            "subtitle": "سجل في بوابة عملاء {company}",
            "name-label": "الاسم الكامل",
            "name-placeholder": "فلان الفلاني",
            "email-label": "عنوان البريد الإلكتروني",
            "email-placeholder": "jane@example.com",
            "phone-label": "رقم الهاتف (اختياري)",
            "phone-placeholder": "+1 555 010 9999",
            "business-label": "اسم الشركة / العمل (اختياري)",
            "business-placeholder": "شركة اللوجستيات",
            "password-label": "كلمة المرور",
            "password-placeholder": "8 أحرف على الأقل",
            "password-confirmation-label": "تأكيد كلمة المرور",
            "password-confirmation-placeholder": "أعد إدخال كلمة المرور",
            "submit-button": "إنشاء حساب",
            "sign-in-link": "هل لديك حساب بالفعل؟ تسجيل الدخول",
            "missing-fields": "يرجى إدخال اسمك وبريدك الإلكتروني وكلمة المرور.",
            "password-too-short": "يجب أن تتكون كلمة المرور من 8 أحرف على الأقل.",
            "password-mismatch": "كلمتا المرور غير متطابقتين.",
            "verification-sent": "تم إنشاء الحساب! يرجى إدخال رمز التحقق المرسل إلى بريدك الإلكتروني.",
            "success": "أهلاً بك! حساب العميل الخاص بك جاهز."
        },
        "verification": {
            "verify-and-continue": "التحقق والمتابعة"
        }
    },
    "portal": {
        "account-type": {
            "company": "حساب شركة",
            "customer": "حساب عميل"
        },
        "user-menu": {
            "account-settings": "إعدادات الحساب",
            "logout": "تسجيل الخروج"
        },
        "header": {
            "support": "الدعم",
            "documents": "المستندات"
        },
        "nav": {
            "workspace": "مساحة العمل",
            "dashboard": "لوحة المعلومات",
            "orders": "الطلبات",
            "billing": "الفواتير",
            "support": "الدعم",
            "documents": "المستندات",
            "preferences": "التفضيلات",
            "address-book": "دفتر العناوين",
            "notifications": "الإشعارات"
        },
        "home": {
            "welcome": "مرحباً، {name}",
            "hero-subtitle": "تتبع الشحنات، والفواتير، والمستندات، وطلبات الدعم من مساحة عمل عملاء واحدة.",
            "new-support-ticket": "تذكرة دعم جديدة",
            "view-billing": "عرض الفواتير",
            "documents": "المستندات",
            "company-workspace": "مساحة عمل عملاء الشركة",
            "customer-workspace": "مساحة عمل العميل"
        },
        "settings": {
            "eyebrow": "الإعدادات",
            "title": "إعدادات الحساب",
            "tabs": {
                "account": "الحساب",
                "members": "الأعضاء"
            },
            "account": {
                "type": "نوع الحساب",
                "type-personal": "حساب عميل شخصي",
                "type-company": "حساب شركة",
                "convert-button": "التحويل إلى حساب شركة",
                "change-password": "تغيير كلمة المرور",
                "change-password-help": "تحديث كلمة المرور المستخدمة لتسجيل الدخول إلى بوابة العملاء.",
                "current-password": "كلمة المرور الحالية",
                "new-password": "كلمة المرور الجديدة",
                "confirm-new-password": "تأكيد كلمة المرور الجديدة",
                "change-password-button": "تغيير كلمة المرور",
                "profile-saved": "تم حفظ تغييرات الملف الشخصي.",
                "validate-password-body": "يجب التحقق من كلمة المرور لتحديث عنوان البريد الإلكتروني للحساب.",
                "password-mismatch": "كلمة المرور الجديدة والتأكيد غير متطابقين.",
                "password-changed": "تم تغيير كلمة المرور بنجاح.",
                "password-change-failed": "فشل تغيير كلمة المرور."
            }
        },
        "orders": {
            "title": "الطلبات",
            "eyebrow": "الطلبات",
            "subtitle": "تتبع عمليات التوصيل، ومراجعة نشاط المسار، وإنشاء طلبات توصيل جديدة.",
            "new-order": "طلب جديد",
            "create-button": "إنشاء",
            "search-placeholder": "البحث في الطلبات",
            "no-orders": "لا توجد طلبات بعد",
            "view-map": "الخريطة",
            "view-table": "الجدول",
            "order-list": "قائمة الطلبات",
            "recent-orders": "الطلبات الأخيرة",
            "create-order-ready-desc": "أنشئ طلب توصيل عندما تكون مستعداً.",
            "create-order": "إنشاء طلب",
            "empty-table-desc": "أنشئ طلباً جديداً عندما تكون جاهزاً لطلب التوصيل.",
            "table": {
                "order": "الطلب",
                "status": "الحالة",
                "scheduled": "الموعد المجدول",
                "created": "تاريخ الإنشاء",
                "actions": "الإجراءات",
                "view-order": "عرض الطلب"
            },
            "details": {
                "activity": "النشاط",
                "no-activity": "لا يوجد نشاط بعد.",
                "details": "التفاصيل",
                "order-id": "معرف الطلب",
                "tracking-number": "رقم التتبع",
                "scheduled": "الموعد المجدول",
                "created": "تاريخ الإنشاء",
                "type": "النوع",
                "dispatched-at": "تم الإرسال في {time}",
                "date-created": "تاريخ الإنشاء: {date}",
                "type-label": "النوع: {type}",
                "pod": "إثبات التسليم",
                "not-required": "غير مطلوب",
                "notes": "الملاحظات",
                "no-notes": "لم يتم تقديم ملاحظات.",
                "purchase-rate": "سعر الشراء",
                "breakdown": "التفاصيل",
                "no-line-items": "لا توجد بنود شراء متاحة.",
                "subtotal": "المجموع الفرعي",
                "tax": "الضريبة",
                "total": "الإجمالي",
                "route": "المسار",
                "all-stops": "جميع المحطات - {count}",
                "payload": "الحمولة",
                "unnamed-item": "عنصر بدون اسم",
                "no-description": "لا يوجد وصف",
                "weight": "الوزن",
                "dimensions": "الأبعاد",
                "no-items": "لا توجد عناصر",
                "no-items-desc": "لم تتم إضافة أي عناصر حمولة إلى هذا الطلب.",
                "proof-of-delivery": "إثبات التسليم",
                "no-pod": "لا يوجد إثبات تسليم",
                "no-pod-desc": "سيظهر إثبات التسليم الملتقط هنا.",
                "documents": "المستندات",
                "uploading": "جارٍ الرفع...",
                "drop-to-attach": "أفلت الملفات لإرفاقها.",
                "file-type-unsupported": "نوع الملف هذا غير مدعوم.",
                "ready-to-upload": "جاهز للرفع",
                "upload-documents": "رفع المستندات",
                "upload-desc": "أفلت الملفات هنا لإضافة الملصقات أو الإيصالات أو مستندات التسليم أو الملفات الداعمة لهذا الطلب.",
                "select-files": "تحديد الملفات",
                "upload-queue": "قائمة انتظار الرفع",
                "no-documents": "لا توجد مستندات بعد",
                "no-documents-desc": "ستظهر الملصقات والإيصالات وملفات الطلبات هنا عند توفرها.",
                "no-label": "لا يوجد ملصق متاح لهذا الطلب بعد.",
                "reschedule-title": "إعادة جدولة الطلب",
                "reschedule-button": "إعادة جدولة",
                "cancel-button": "إلغاء",
                "cancel-confirm-title": "هل تريد إلغاء هذا الطلب؟",
                "cancel-confirm-body": "سيؤدي هذا إلى إلغاء طلب التوصيل لهذا الطلب.",
                "cancel-confirm-button": "إلغاء الطلب",
                "order-canceled": "تم إلغاء الطلب.",
                "choose-time": "اختر وقتاً جديداً للتسليم قبل إعادة الجدولة.",
                "order-rescheduled": "تمت إعادة جدولة الطلب.",
                "unable-attach": "تعذر إرفاق هذا الملف بالطلب.",
                "file-attached": "تم إرفاق الملف.",
                "delete-title": "حذف الملف؟",
                "delete-body": "سيؤدي هذا إلى إزالة الملف من هذا الطلب.",
                "delete-button": "حذف",
                "unable-identify": "تعذر التعرف على هذا الملف.",
                "file-removed": "تمت إزالة الملف.",
                "file-unavailable-download": "هذا الملف غير متاح للتنزيل بعد."
            },
            "tracking": {
                "tracking": "التتبع",
                "current-eta": "الوقت المتوقع للوصول الحالي",
                "live": "مباشر",
                "pending": "قيد الانتظار",
                "eta-desc": "تقدير بناءً على أحدث معلومات مسار التوصيل.",
                "remaining-route": "المسار المتبقي",
                "remaining-distance": "متبقي {distance}",
                "distance-pending": "ستظهر المسافة بمجرد توفر التتبع.",
                "current-stop": "المحطة الحالية",
                "eta": "الوقت المقدر للوصول:",
                "eta-confidence": "دقة وقت الوصول المقدر",
                "updated": "تم التحديث {time}",
                "dispatched-title": "تم إرسال طلبك",
                "dispatched-body": "قبل فريق التوصيل هذا الطلب. سيظهر وقت الوصول المتوقع المباشر بمجرد بدء المسار.",
                "not-started-title": "طلبك لم يبدأ بعد",
                "not-started-body": "تم استلام الطلب وبانتظار الإرسال. ستظهر تحديثات التتبع هنا مع تحرك الطلب.",
                "unavailable-title": "التتبع غير متاح بعد",
                "unavailable-body": "سيظهر وقت الوصول المتوقع المباشر وتقدم المسار بمجرد توفر بيانات الحركة لهذا الطلب."
            },
            "list-card": {
                "pickup": "الاستلام",
                "waypoints": "نقاط المسار",
                "additional-stop": "محطة إضافية واحدة",
                "additional-stops": "{count} محطات إضافية",
                "return": "العودة",
                "dropoff": "التسليم"
            },
            "entity-types": {
                "entity": {
                    "label": "كيان",
                    "description": "كيان عام قياسي يمثل عنصراً."
                },
                "parcel": {
                    "label": "طرد",
                    "description": "طرد أو حزمة قياسية تستخدم في التسعير القائم على الطرود."
                },
                "package": {
                    "label": "حزمة",
                    "description": "صندوق، طرد، ظرف، أو حزمة عامة."
                },
                "product": {
                    "label": "منتج",
                    "description": "منتج قابل للبيع أو عنصر كتالوج."
                },
                "item": {
                    "label": "عنصر",
                    "description": "عنصر مخزون عام عند عدم وجود نوع أكثر دقة."
                },
                "sku": {
                    "label": "وحدة حفظ المخزون (SKU)",
                    "description": "وحدة حفظ المخزون أو قطعة مخزون متبعة."
                },
                "document": {
                    "label": "مستند",
                    "description": "أوراق أو ملصقات أو مستندات."
                },
                "envelope": {
                    "label": "ظرف",
                    "description": "مغلف مستندات مسطح أو ظرف بريدي."
                },
                "box": {
                    "label": "صندوق",
                    "description": "وحدة شحن واحدة في صندوق."
                },
                "carton": {
                    "label": "كرتونة",
                    "description": "كرتونة أو صندوق أو عبوة فردية."
                },
                "case": {
                    "label": "صندوق شحن (Case)",
                    "description": "بضائع معبأة في صناديق أو حافظة مجمعة."
                },
                "bundle": {
                    "label": "حزمة مربوطة",
                    "description": "عناصر مربوطة أو مجمعة تشحن معاً."
                },
                "bag": {
                    "label": "كيس / حقيبة",
                    "description": "بضائع في أكياس أو أكياس قماشية أو عبوات."
                },
                "tote": {
                    "label": "صندوق نقل (Tote)",
                    "description": "حاوية نقل قابلة لإعادة الاستخدام أو سلة."
                },
                "crate": {
                    "label": "قفص خشبي",
                    "description": "قفص صلب أو وحدة شحن شبكية."
                },
                "pallet": {
                    "label": "منصة نقالة (طبلية)",
                    "description": "شحن على منصات نقالة أو بضائع مجمعة."
                },
                "container": {
                    "label": "حاوية",
                    "description": "شحنة حاويات أو حاوية تخزين."
                },
                "freight": {
                    "label": "شحن بضائع",
                    "description": "بضائع شحن سائبة أو وحدة شحن كبيرة."
                },
                "cargo": {
                    "label": "حمولة عامة",
                    "description": "حمولة عامة غير مصنفة بدقة أكبر."
                },
                "equipment": {
                    "label": "معدات",
                    "description": "أدوات أو آلات أو معدات تشغيلية."
                },
                "machinery": {
                    "label": "آليات",
                    "description": "آلات صناعية أو وحدة ميكانيكية كبيرة."
                },
                "asset": {
                    "label": "أصل",
                    "description": "أصل عمل متبع أو عنصر قابل للإرجاع."
                },
                "return": {
                    "label": "مرتجع",
                    "description": "بضائع مرتجعة أو عنصر لوجستيات عكسية."
                },
                "sample": {
                    "label": "عينة",
                    "description": "عينة للتجربة أو العرض أو الفحص."
                },
                "spare_part": {
                    "label": "قطعة غيار",
                    "description": "مكون بديل أو قطعة صيانة."
                },
                "medical_supply": {
                    "label": "مستلزمات طبية",
                    "description": "عنصر توصيل رعاية صحية أو مخبري أو طبي."
                },
                "food": {
                    "label": "طعام",
                    "description": "طعام معد أو وجبة أو مواد بقالة."
                },
                "beverage": {
                    "label": "مشروبات",
                    "description": "مشروب أو سائل أو شحنة معبأة."
                },
                "retail_goods": {
                    "label": "بضائع تجزئة",
                    "description": "بضائع استهلاكية عامة أو بضائع تجزئة."
                }
            },
            "form": {
                "details": "التفاصيل",
                "order-type": "نوع الطلب",
                "select-type": "اختر نوع الطلب",
                "scheduled-at": "مجدول في",
                "require-pod": "طلب إثبات التسليم",
                "proof-method": "طريقة الإثبات",
                "select-method": "اختر طريقة الإثبات",
                "route": "المسار",
                "multi-dropoff": "طلب متعدد نقاط التسليم",
                "required": "مطلوب",
                "waypoint": "نقطة المسار {index}",
                "select-waypoint": "اختر نقطة المسار {index}",
                "pickup": "الاستلام",
                "dropoff": "التسليم",
                "edit-address": "تعديل العنوان",
                "edit": "تعديل",
                "select-pickup": "اختر موقع الاستلام",
                "select-dropoff": "اختر موقع التسليم",
                "return": "العودة",
                "select-return": "اختر موقع العودة",
                "new-address": "عنوان جديد",
                "add-waypoint": "إضافة نقطة مسار",
                "save-address": "حفظ العنوان",
                "cancel": "إلغاء",
                "edit-address-title": "تعديل العنوان",
                "save-changes": "حفظ التغييرات",
                "address-updated": "تم تحديث العنوان.",
                "address-saved": "تم حفظ العنوان.",
                "items": "العناصر",
                "item": "العنصر {index}",
                "name": "الاسم",
                "name-placeholder": "طرد، طبلية، ظرف",
                "item-type": "نوع العنصر",
                "select-item-type": "اختر نوع العنصر",
                "description": "الوصف",
                "description-placeholder": "ملاحظات مناولة أو وصف للعنصر (اختياري)",
                "weight": "الوزن",
                "dimensions": "الأبعاد",
                "length": "الطول",
                "width": "العرض",
                "height": "الارتفاع",
                "no-items": "لم تتم إضافة عناصر",
                "no-items-desc": "أضف عناصر عندما تحتاج شركة النقل إلى تفاصيل الطرد أو أبعاده أو مراجعه.",
                "add-item": "إضافة عنصر",
                "service": "الخدمة",
                "loading-quotes": "جارٍ تحميل عروض أسعار الخدمة...",
                "no-quotes": "لا توجد عروض أسعار للخدمة",
                "no-quotes-desc": "لم تتطابق أي أسعار خدمة متاحة مع هذا الطلب.",
                "add-route-details": "إضافة تفاصيل المسار",
                "add-route-details-desc": "حدد نوع الطلب والاستلام والتسليم لعرض عروض أسعار الخدمة.",
                "documents": "المستندات",
                "attach-docs": "إرفاق مستندات الطلب",
                "attach-desc": "أفلت الملصقات أو قسائم التعبئة أو الصور المرجعية أو المستندات الداعمة هنا.",
                "select-files": "تحديد الملفات",
                "upload-queue": "قائمة انتظار الرفع",
                "notes": "الملاحظات",
                "notes-placeholder": "أي معلومات يجب أن يعرفها فريق العمليات.",
                "address-label": "تسمية العنوان",
                "address-label-placeholder": "مستودع، مكتب، منزل...",
                "street-address": "عنوان الشارع",
                "street-address-placeholder": "أدخل عنوان الاستلام أو التسليم",
                "contact-phone": "هاتف الاتصال",
                "contact-phone-placeholder": "رقم هاتف اختياري",
                "latitude": "خط العرض",
                "longitude": "خط الطول",
                "optional": "اختياري",
                "validation-warning": "حدد نوع الطلب ومحطتي مسار على الأقل قبل إنشاء الطلب.",
                "order-created": "تم إنشاء الطلب.",
                "payment-title": "إتمام الدفع لخدمة {type}",
                "payment-failed": "تعذر بدء عملية الدفع الآمنة. يرجى المحاولة مرة أخرى.",
                "finalizing-title": "جارٍ إنهاء عملية الشراء",
                "finalizing-message": "جارٍ إتمام الشراء، يرجى عدم التحديث أو الخروج من النافذة...",
                "payment-error": "حدث خطأ أثناء محاولة إتمام الشراء."
            }
        },
        "widgets": {
            "recent-orders": {
                "title": "الطلبات الأخيرة",
                "subtitle": "أحدث الشحنات لهذا الحساب",
                "empty": "لا توجد طلبات حديثة."
            },
            "active-orders": {
                "title": "الطلبات النشطة"
            },
            "completed-orders": {
                "title": "الطلبات المكتملة"
            },
            "open-tickets": {
                "title": "التذاكر المفتوحة"
            },
            "pending-actions": {
                "title": "إجراءات معلقة",
                "subtitle": "العناصر التي قد تتطلب الاهتمام",
                "empty": "لا يوجد شيء يتطلب الاهتمام الآن.",
                "error": "تعذر تحميل الإجراءات المعلقة."
            },
            "unpaid-invoices": {
                "title": "الفواتير غير المدفوعة"
            }
        },
        "support": {
            "eyebrow": "مركز الدعم",
            "title": "تذاكر الدعم",
            "subtitle": "تتبع طلبات الدعم المتعلقة بالطلبات والفواتير والمستندات والحساب.",
            "new-ticket": "تذكرة دعم جديدة",
            "create-ticket": "إنشاء تذكرة",
            "back-to-support": "العودة إلى الدعم",
            "empty-title": "لا توجد تذاكر دعم بعد",
            "empty-desc": "أنشئ تذكرة عندما تحتاج إلى مساعدة بخصوص طلب أو فاتورة أو مستند أو استفسار عن الحساب.",
            "ticket-created": "تم إنشاء تذكرة الدعم.",
            "not-found-title": "لم يتم العثور على التذكرة",
            "not-found-desc": "تعذر تحميل تذكرة الدعم هذه أو أنها لم تعد متوفرة لهذا الحساب.",
            "table": {
                "ticket": "التذكرة",
                "priority": "الأولوية",
                "status": "الحالة",
                "updated": "تاريخ التحديث"
            },
            "form": {
                "subtitle": "أرسل استفساراتك حول الطلبات أو الفواتير أو المستندات أو الحساب إلى فريق الدعم.",
                "subject": "الموضوع",
                "subject-placeholder": "ما الذي تحتاج إلى مساعدة بشأنه؟",
                "order": "الطلب",
                "order-help": "مرجع طلب اختياري.",
                "select-order": "اختر الطلب ذي الصلة",
                "category": "الفئة",
                "select-category": "اختر الفئة",
                "priority": "الأولوية",
                "select-priority": "اختر الأولوية",
                "tags": "الوسوم",
                "tags-help": "وسوم اختيارية تساعد فريق الدعم في توجيه طلبك.",
                "add-tags": "إضافة وسوم",
                "details": "التفاصيل",
                "details-placeholder": "أضف تفاصيل لفريق الدعم."
            },
            "details": {
                "created": "تاريخ الإنشاء",
                "last-updated": "آخر تحديث",
                "attachment": "المرفق",
                "attachments": "المرفقات",
                "correspondence": "المراسلات",
                "correspondence-subtitle": "قم بالرد هنا لربط كل تحديث بهذه التذكرة.",
                "no-replies": "لا توجد ردود بعد. سيظهر رد فريق الدعم هنا.",
                "ticket-details": "تفاصيل التذكرة",
                "ticket": "التذكرة",
                "status": "الحالة",
                "priority": "الأولوية",
                "related-order": "الطلب المرتبط",
                "tags": "الوسوم",
                "timeline": "الجدول الزمني",
                "none": "لا يوجد"
            }
        },
        "billing": {
            "eyebrow": "مركز الفواتير",
            "title": "الفواتير",
            "subtitle": "عرض الفواتير والأرصدة والإيصالات وحالة الدفع.",
            "open-payment-link": "فتح رابط الدفع",
            "invoice-details-subtitle": "تفاصيل الفاتورة، ومعاينة البنود، وحالة الدفع.",
            "preview": "معاينة",
            "notes": "الملاحظات",
            "order": "الطلب",
            "empty-title": "لا توجد فواتير بعد",
            "empty-desc": "ستظهر الفواتير والإيصالات والأرصدة هنا عند توفر سجلات الفواتير لهذا الحساب.",
            "no-line-items": "لا توجد بنود مسجلة لهذه الفاتورة.",
            "table": {
                "invoice": "الفاتورة",
                "order": "الطلب",
                "due": "تاريخ الاستحقاق",
                "status": "الحالة",
                "balance": "الرصيد"
            },
            "summary": {
                "status": "الحالة",
                "invoice-date": "تاريخ الفاتورة",
                "due-date": "تاريخ الاستحقاق",
                "balance": "الرصيد"
            },
            "preview-table": {
                "description": "الوصف",
                "qty": "الكمية",
                "unit": "الوحدة",
                "amount": "المبلغ"
            },
            "totals": {
                "subtotal": "المجموع الفرعي",
                "tax": "الضريبة",
                "total": "الإجمالي",
                "paid": "المدفوع",
                "balance-due": "الرصيد المستحق"
            }
        },
        "documents": {
            "eyebrow": "مكتبة المستندات",
            "title": "المستندات",
            "subtitle": "تنزيل الملصقات وإثباتات التسليم والصور والفواتير والإيصالات وملفات الطلبات.",
            "unavailable": "غير متوفر",
            "empty-title": "لا توجد مستندات بعد",
            "empty-desc": "ستظهر الملصقات وإثباتات التسليم والصور والفواتير والإيصالات وملفات الطلبات هنا عند توفرها.",
            "table": {
                "document": "المستند",
                "type": "النوع",
                "order": "الطلب",
                "created": "تاريخ الإنشاء",
                "actions": "الإجراءات"
            }
        },
        "address-book": {
            "eyebrow": "المواقع المحفوظة",
            "title": "دفتر العناوين",
            "subtitle": "إدارة مواقع الاستلام والتسليم والفواتير والتوصيل المتكرر لحساب العميل هذا.",
            "new-place": "موقع جديد",
            "edit-place": "تعديل الموقع",
            "remove-place": "إزالة الموقع",
            "empty-title": "لا توجد مواقع محفوظة بعد",
            "empty-desc": "أضف مواقع الاستلام والتسليم المستخدمة بشكل متكرر لتسريع عملية إنشاء الطلبات.",
            "table": {
                "place": "الموقع",
                "address": "العنوان",
                "phone": "الهاتف",
                "actions": "الإجراءات"
            }
        },
        "notifications": {
            "eyebrow": "إعدادات التواصل",
            "title": "تفضيلات الإشعارات",
            "subtitle": "اختر أحداث بوابة العملاء التي ترغب في حفظها كتفضيلات تواصل لهذا الحساب.",
            "info-block": "يتم تخزين هذه التفضيلات في حساب البوابة الخاص بك. ويعتمد تسليم إشعارات الأحداث الفعلية على قواعد إشعارات المشغل المكونة في Fleetbase.",
            "save-button": "حفظ التفضيلات",
            "saved-success": "تم حفظ تفضيلات الإشعارات.",
            "groups": {
                "orders": "الطلبات",
                "orders-desc": "تحديثات تشغيلية أثناء انتقال شحناتك خلال الإرسال والتسليم.",
                "billing": "الفواتير",
                "billing-desc": "تحديثات حالة الفواتير والمدفوعات من دفتر حسابك.",
                "support": "الدعم",
                "support-desc": "تحديثات عند حدوث أي تغيير في تذاكر دعم العملاء الخاصة بك.",
                "documents": "المستندات",
                "documents-desc": "تنبيهات عند توفر الملصقات أو إثباتات التسليم أو الإيصالات أو الملفات ذات الصلة."
            },
            "labels": {
                "order_created": "تم إنشاء الطلب",
                "order_dispatched": "تم إرسال الطلب",
                "order_delayed": "تأخر الطلب",
                "driver_nearby": "السائق قريب",
                "order_delivered": "تم توصيل الطلب",
                "invoice_due": "الفاتورة مستحقة",
                "invoice_paid": "تم دفع الفاتورة",
                "ticket_updated": "تم تحديث التذكرة",
                "document_available": "المستند متاح"
            }
        },
        "members": {
            "title": "الأعضاء",
            "subtitle": "إدارة الأشخاص الذين يمكنهم الوصول إلى مساحة عمل عملاء الشركة هذه.",
            "reload": "إعادة تحميل",
            "tab-existing": "جهة اتصال حالية",
            "tab-new": "جهة اتصال جديدة",
            "select-contact": "اختر جهة اتصال حالية",
            "contact-label": "جهة الاتصال",
            "role-label": "الدور",
            "select-role": "اختر الدور",
            "name-label": "الاسم",
            "name-placeholder": "اسم العضو",
            "email-label": "البريد الإلكتروني",
            "email-placeholder": "email@example.com",
            "phone-label": "الهاتف",
            "create-login": "إنشاء حساب تسجيل دخول",
            "add-member": "إضافة عضو",
            "remove": "إزالة",
            "no-members": "لم تتم إضافة أي أعضاء بعد.",
            "empty-company-title": "إضافة أعضاء باستخدام حساب شركة",
            "empty-company-desc": "قم بتحويل حساب العميل الخاص بك إلى حساب شركة لدعوة أشخاص إضافيين إلى مساحة العمل هذه.",
            "convert-button": "التحويل إلى حساب شركة",
            "member-added": "تمت إضافة العضو.",
            "member-removed": "تمت إزالة العضو.",
            "roles": {
                "admin": "مسؤول",
                "manager": "مدير",
                "member": "عضو"
            }
        },
        "modals": {
            "convert-to-company": {
                "title": "التحويل إلى حساب شركة",
                "accept-button": "تحويل الحساب",
                "banner-title": "إنشاء مساحة عمل للشركة",
                "banner-desc": "يمكن لحسابات الشركات إضافة أعضاء مع الاحتفاظ بسجل الطلبات والفواتير والمستندات والدعم مرتبطاً بمساحة عمل العميل نفسها.",
                "company-name": "اسم الشركة",
                "company-name-placeholder": "اسم الشركة",
                "email": "البريد الإلكتروني",
                "email-placeholder": "billing@example.com",
                "phone": "الهاتف",
                "success": "تم إنشاء حساب الشركة."
            },
            "place-form": {
                "name": "الاسم",
                "name-placeholder": "الاسم",
                "street1": "الشارع 1",
                "street1-placeholder": "الشارع 1",
                "searching-addresses": "جارٍ البحث عن العناوين...",
                "street2": "الشارع 2",
                "neighborhood": "الحي",
                "building": "المبنى",
                "security-access-code": "رمز الدخول الأمني",
                "postal-code": "الرمز البريدي",
                "city": "المدينة",
                "state": "المنطقة / الولاية",
                "country": "الدولة",
                "coordinates": "الإحداثيات",
                "phone": "الهاتف"
            },
            "reschedule": {
                "name": "وقت التسليم الجديد",
                "help-text": "اختر تاريخ ووقت التسليم المفضل لهذا الطلب.",
                "placeholder": "اختر التاريخ والوقت"
            },
            "route-list": {
                "completed": "مكتمل",
                "current-stop": "المحطة الحالية",
                "expand": "توسيع",
                "collapse": "طي",
                "more-stops": "{count} محطات إضافية",
                "new-order-route": "مسار طلب جديد"
            }
        },
        "admin-settings": {
            "title": "إعدادات بوابة العملاء",
            "access-url": "الوصول إلى بوابة العملاء",
            "access-url-help": "أدخل الاسم المعرف (Slug) في الرابط حيث يمكن الوصول إلى بوابة العملاء الخاصة بك.",
            "access-url-placeholder": "رابط بوابة العملاء الخاصة بك",
            "available-order-types": "أنواع الطلبات المتاحة",
            "available-order-types-help": "اختر أنواع الطلبات التي يمكن للعملاء إنشاؤها من البوابة. قم بإلغاء تحديد الكل لتعطيل إنشاء طلبات العملاء.",
            "no-order-types": "لا توجد أنواع طلبات متاحة لهذه المؤسسة.",
            "quoteable-service-rates": "أسعار الخدمات القابلة للتسعير",
            "quoteable-service-rates-help": "اختر أسعار الخدمات التي يمكن الاستعلام عنها عند طلب العملاء لعروض الأسعار. قم بإلغاء تحديد الكل لعدم إرجاع أي عروض أسعار.",
            "no-service-rates": "لا توجد أسعار خدمات متاحة لهذه المؤسسة.",
            "enable-stripe": "تفعيل مدفوعات Stripe",
            "stripe-label": "طلب الدفع عبر Stripe عندما يختار العميل عرض سعر الخدمة",
            "stripe-onboarding-warning": "يجب إكمال التهيئة الخاصة بـ Stripe قبل تفعيل مدفوعات بوابة العملاء.",
            "complete-onboarding-button": "إكمال تهيئة المدفوعات",
            "stripe-configured": "تم ضبط Stripe.",
            "stripe-not-configured": "لم يتم ضبط Stripe. يجب على مسؤول النظام ضبط Stripe قبل قبول مدفوعات العملاء.",
            "save-button": "حفظ الإعدادات",
            "saved-success": "تم حفظ إعدادات بوابة العملاء.",
            "stripe-required-warning": "يجب ضبط Stripe قبل تفعيل مدفوعات بوابة العملاء."
        }
    }
}

target_file = 'packages/customer-portal/translations/ar-ae.yaml'
with open(target_file, 'w', encoding='utf-8') as f:
    yaml.dump(ar_portal, f, allow_unicode=True, default_flow_style=False, sort_keys=False)

print(f"Successfully generated {target_file}")
