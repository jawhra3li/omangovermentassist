"""
action_rules.py

Fast Rule Engine

Checks simple actions before using Gemini.
"""

RULES = {

    # ==========================================
    # Authentication
    # ==========================================

    "رقمي المدني": {
        "action": "LOGIN",
        "target": "citizen",
    },

    "سجل دخولي": {
        "action": "LOGIN",
        "target": "citizen",
    },

    "تسجيل الدخول": {
        "action": "LOGIN",
        "target": "citizen",
    },

    "login": {
        "action": "LOGIN",
        "target": "citizen",
    },

    # ==========================================
    # Business Registration
    # ==========================================

    "سجل تجاري جديد": {
        "action": "CREATE_BUSINESS",
        "target": "business_platform",
    },

    "إنشاء سجل تجاري": {
        "action": "CREATE_BUSINESS",
        "target": "business_platform",
    },

    "افتح سجل تجاري": {
        "action": "CREATE_BUSINESS",
        "target": "business_platform",
    },

    "أريد سجل تجاري": {
        "action": "CREATE_BUSINESS",
        "target": "business_platform",
    },

    "انشئ سجل تجاري": {
        "action": "CREATE_BUSINESS",
        "target": "business_platform",
    },

    "أنشئ سجل تجاري": {
        "action": "CREATE_BUSINESS",
        "target": "business_platform",
    },

    # ==========================================
    # View Businesses
    # ==========================================

    "اعرض سجلاتي التجارية": {
        "action": "VIEW_BUSINESSES",
        "target": "business_platform",
    },

    "سجلاتي التجارية": {
        "action": "VIEW_BUSINESSES",
        "target": "business_platform",
    },

    "عرض سجلاتي": {
        "action": "VIEW_BUSINESSES",
        "target": "business_platform",
    },

    # ==========================================
    # Renew Business
    # ==========================================

    "جدد السجل": {
        "action": "RENEW_BUSINESS",
        "target": "business_platform",
    },

    "تجديد السجل": {
        "action": "RENEW_BUSINESS",
        "target": "business_platform",
    },

    # ==========================================
    # Cancel Business
    # ==========================================

    "ألغ السجل": {
        "action": "CANCEL_BUSINESS",
        "target": "business_platform",
    },

    "الغ السجل": {
        "action": "CANCEL_BUSINESS",
        "target": "business_platform",
    },

    "إلغاء السجل": {
        "action": "CANCEL_BUSINESS",
        "target": "business_platform",
    },
    
    # ==========================================
    # Ministry of Labour
    # ==========================================

    "تصاريح العمل": {
        "action": "VIEW_WORK_PERMITS",
        "target": "labour_services",
    },

    "اعرض تصاريح العمل": {
        "action": "VIEW_WORK_PERMITS",
        "target": "labour_services",
    },

    "تصريح العمل": {
        "action": "VIEW_WORK_PERMITS",
        "target": "labour_services",
    },

    "أنشئ تصريح عمل": {
        "action": "CREATE_WORK_PERMIT",
        "target": "labour_services",
    },

    "انشئ تصريح عمل": {
        "action": "CREATE_WORK_PERMIT",
        "target": "labour_services",
    },

    "إصدار تصريح عمل": {
        "action": "CREATE_WORK_PERMIT",
        "target": "labour_services",
    },

    "جدد تصريح العمل": {
        "action": "RENEW_WORK_PERMIT",
        "target": "labour_services",
    },

    "تجديد تصريح العمل": {
        "action": "RENEW_WORK_PERMIT",
        "target": "labour_services",
    },

    "ألغ تصريح العمل": {
        "action": "CANCEL_WORK_PERMIT",
        "target": "labour_services",
    },

    "الغ تصريح العمل": {
        "action": "CANCEL_WORK_PERMIT",
        "target": "labour_services",
    },

    "إلغاء تصريح العمل": {
        "action": "CANCEL_WORK_PERMIT",
        "target": "labour_services",
    },

    # ==========================================
    # Ministry of Transport
    # ==========================================

    "اشتراكاتي": {
        "action": "VIEW_INTERNET_SERVICES",
        "target": "transport_services",
    },

    "خدمات الإنترنت": {
        "action": "VIEW_INTERNET_SERVICES",
        "target": "transport_services",
    },

    "اعرض اشتراكاتي": {
        "action": "VIEW_INTERNET_SERVICES",
        "target": "transport_services",
    },

    "التغطية": {
        "action": "CHECK_NETWORK_COVERAGE",
        "target": "transport_services",
    },

    "تغطية الشبكة": {
        "action": "CHECK_NETWORK_COVERAGE",
        "target": "transport_services",
    },

    "شركات الاتصالات": {
        "action": "VIEW_PROVIDERS",
        "target": "transport_services",
    },

    "مزودي الخدمة": {
        "action": "VIEW_PROVIDERS",
        "target": "transport_services",
    },

    "اشترك إنترنت": {
        "action": "REQUEST_INTERNET_SERVICE",
        "target": "transport_services",
    },

    "طلب إنترنت": {
        "action": "REQUEST_INTERNET_SERVICE",
        "target": "transport_services",
    },

    # ==========================================
    # Ministry of Commerce Website
    # ==========================================

    "وزارة التجارة": {
        "action": "OPEN_URL",
        "target": "business_platform",
    },

    "استثمر بسهولة": {
        "action": "OPEN_URL",
        "target": "business_platform",
    },

    "شركة": {
        "action": "OPEN_URL",
        "target": "business_platform",
    },

    "سجل تجاري": {
        "action": "OPEN_URL",
        "target": "business_platform",
    },

    # ==========================================
    # Cancel Appointment
    # ==========================================

    "احذف موعدي": {
        "action": "CANCEL_APPOINTMENT",
        "target": "health_services",
    },

    "احذف الموعد": {
        "action": "CANCEL_APPOINTMENT",
        "target": "health_services",
    },

    "الغ موعدي": {
        "action": "CANCEL_APPOINTMENT",
        "target": "health_services",
    },

    "الغ الموعد": {
        "action": "CANCEL_APPOINTMENT",
        "target": "health_services",
    },

    "إلغاء موعدي": {
        "action": "CANCEL_APPOINTMENT",
        "target": "health_services",
    },

    "إلغاء الموعد": {
        "action": "CANCEL_APPOINTMENT",
        "target": "health_services",
    },

    # ==========================================
    # Reschedule Appointment
    # ==========================================

    "غير موعدي": {
        "action": "RESCHEDULE_APPOINTMENT",
        "target": "health_services",
    },

    "غير الموعد": {
        "action": "RESCHEDULE_APPOINTMENT",
        "target": "health_services",
    },

    "عدل موعدي": {
        "action": "RESCHEDULE_APPOINTMENT",
        "target": "health_services",
    },

    "عدل الموعد": {
        "action": "RESCHEDULE_APPOINTMENT",
        "target": "health_services",
    },

    "أجل موعدي": {
        "action": "RESCHEDULE_APPOINTMENT",
        "target": "health_services",
    },

    "إعادة جدولة": {
        "action": "RESCHEDULE_APPOINTMENT",
        "target": "health_services",
    },

    # ==========================================
    # Book Appointment
    # ==========================================

    "احجز موعد": {
        "action": "BOOK_APPOINTMENT",
        "target": "health_services",
    },

    "حجز موعد": {
        "action": "BOOK_APPOINTMENT",
        "target": "health_services",
    },

    "أريد موعد": {
        "action": "BOOK_APPOINTMENT",
        "target": "health_services",
    },

    "مستشفى": {
        "action": "BOOK_APPOINTMENT",
        "target": "health_services",
    },

    "عيادة": {
        "action": "BOOK_APPOINTMENT",
        "target": "health_services",
    },

    "موعد": {
        "action": "BOOK_APPOINTMENT",
        "target": "health_services",
    },

    # ==========================================
    # View Appointments
    # ==========================================

    "اعرض مواعيدي": {
        "action": "VIEW_APPOINTMENTS",
        "target": "health_services",
    },

    "عرض مواعيدي": {
        "action": "VIEW_APPOINTMENTS",
        "target": "health_services",
    },

    "مواعيدي": {
        "action": "VIEW_APPOINTMENTS",
        "target": "health_services",
    },

    "المواعيد": {
        "action": "VIEW_APPOINTMENTS",
        "target": "health_services",
    },

    # ==========================================
    # Housing Services
    # ==========================================

    "اعرض أراضي": {
        "action": "VIEW_PROPERTIES",
        "target": "housing_services",
    },

    "اعرض ممتلكاتي": {
        "action": "VIEW_PROPERTIES",
        "target": "housing_services",
    },

    "أراضي": {
        "action": "VIEW_PROPERTIES",
        "target": "housing_services",
    },

    "ممتلكاتي": {
        "action": "VIEW_PROPERTIES",
        "target": "housing_services",
    },

    "انقل ملكية": {
        "action": "TRANSFER_PROPERTY",
        "target": "housing_services",
    },

    "نقل ملكية": {
        "action": "TRANSFER_PROPERTY",
        "target": "housing_services",
    },

    "استخرج سند": {
        "action": "ISSUE_TITLE_DEED",
        "target": "housing_services",
    },

    "سند الملكية": {
        "action": "ISSUE_TITLE_DEED",
        "target": "housing_services",
    },

    "تفاصيل الأرض": {
        "action": "PROPERTY_DETAILS",
        "target": "housing_services",
    },

    # ==========================================
    # Royal Oman Police (ROP)
    # ==========================================

    "اعرض مركباتي": {
        "action": "VIEW_VEHICLES",
        "target": "rop_services",
    },

    "مركباتي": {
        "action": "VIEW_VEHICLES",
        "target": "rop_services",
    },

    "سياراتي": {
        "action": "VIEW_VEHICLES",
        "target": "rop_services",
    },

    "اعرض مخالفاتي": {
        "action": "VIEW_TRAFFIC_FINES",
        "target": "rop_services",
    },

    "مخالفاتي": {
        "action": "VIEW_TRAFFIC_FINES",
        "target": "rop_services",
    },

    "المخالفات": {
        "action": "VIEW_TRAFFIC_FINES",
        "target": "rop_services",
    },
}


def check_rules(question: str):
    question = question.lower().strip()

    best_action = None
    best_length = -1

    for keyword, action in RULES.items():
        if keyword.lower() in question:
            if len(keyword) > best_length:
                best_length = len(keyword)
                best_action = action.copy()

    return best_action