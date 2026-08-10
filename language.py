
import streamlit as st


# =========================================================
# TRANSLATIONS
# =========================================================

TRANSLATIONS = {

    # =====================================================
    # ARABIC
    # =====================================================

    "ar": {

        # -------------------------------------------------
        # General
        # -------------------------------------------------

        "app_title":
            "مساعد الحكومة العُمانية",

        "app_subtitle":
            "مساعدك الرقمي للخدمات الحكومية",

        "assistant_title":
            "مساعد الحكومة العُمانية",

        "welcome":
            "مرحبًا بعودتك 👋",

        "dashboard_subtitle":
            "لوحة خدماتك الحكومية",

        # -------------------------------------------------
        # Sidebar
        # -------------------------------------------------

        "government_ministries":
            "الجهات الحكومية",

        "health":
            "وزارة الصحة",

        "commerce":
            "وزارة التجارة والصناعة وترويج الاستثمار",

        "labour":
            "وزارة العمل",

        "housing":
            "وزارة الإسكان والتخطيط العمراني",

        "rop":
            "شرطة عُمان السلطانية",

        "transport":
            "وزارة النقل والاتصالات وتقنية المعلومات",

        "government_services":
            "الخدمات الحكومية",

        "guest_mode":
            "الوضع العام",

        "guest_mode_description":
            "الوضع العام — معلومات عامة عن الخدمات الحكومية فقط",

        "current_mode":
            "الوضع الحالي",

        "switch_guest":
            "التبديل إلى الوضع العام",

        "switch_services":
            "الخدمات الحكومية",

        "logout":
            "تسجيل الخروج",

        "login":
            "تسجيل الدخول",

        # -------------------------------------------------
        # Account
        # -------------------------------------------------

        "account_active":
            "الحساب نشط",

        "civil_id":
            "الرقم المدني",

        "name":
            "الاسم",

        "governorate":
            "المحافظة",

        # -------------------------------------------------
        # Dashboard
        # -------------------------------------------------

        "citizen_information":
            "معلومات المواطن",

        "my_services":
            "خدماتي الحكومية",

        "appointments":
            "المواعيد",

        "healthcare_appointments":
            "المواعيد الصحية",

        "businesses":
            "السجلات التجارية",

        "registered_businesses":
            "السجلات التجارية المسجلة",

        "work_permits":
            "تصاريح العمل",

        "work_permits_desc":
            "تصاريح العمل المسجلة",

        "properties":
            "العقارات",

        "registered_properties":
            "العقارات المسجلة",

        "vehicles":
            "المركبات",

        "registered_vehicles":
            "المركبات المسجلة",

        "driving_license":
            "رخصة القيادة",

        "license_status":
            "حالة رخصة القيادة",

        "active":
            "سارية",

        "total":
            "الإجمالي",

        # -------------------------------------------------
        # Quick Access
        # -------------------------------------------------

        "quick_access":
            "الوصول السريع",

        "quick_access_subtitle":
            "الوصول إلى خدماتك الأكثر استخدامًا",

        "view_appointments":
            "عرض المواعيد",

        "view_vehicles":
            "عرض المركبات",

        "view_businesses":
            "عرض السجلات التجارية",

        # -------------------------------------------------
        # Status
        # -------------------------------------------------

        "pending":
            "قيد المراجعة",

        "approved":
            "تمت الموافقة",

        # -------------------------------------------------
        # Language
        # -------------------------------------------------

        "language":
            "اللغة",

        "arabic":
            "العربية",

        "english":
            "English",

        # -------------------------------------------------
        # Chat
        # -------------------------------------------------

        "chat_placeholder":
            "اكتب استفسارك عن الخدمات الحكومية...",

        "guest_chat_placeholder":
            "اكتب استفسارًا عامًا عن الخدمات الحكومية...",

        "services_chat_placeholder":
            "اكتب استفسارك عن خدماتك الحكومية...",

        "thinking":
            "جاري التفكير...",

        # -------------------------------------------------
        # Login
        # -------------------------------------------------

        "login_message":
            "يرجى إدخال الرقم المدني للوصول إلى خدماتك الحكومية الشخصية.",

        "civil_id_placeholder":
            "أدخل الرقم المدني المكون من 8 أرقام",

        "enter_civil_id":
            "يرجى إدخال الرقم المدني.",

        "invalid_civil_id":
            "يجب أن يتكون الرقم المدني من 8 أرقام.",

        "login_success":
            "تم تسجيل الدخول بنجاح.",

        # -------------------------------------------------
        # Sources
        # -------------------------------------------------

        "sources":
            "المصادر",

        "page":
            "صفحة",

        # -------------------------------------------------
        # Errors
        # -------------------------------------------------

        "action_error":
            "تعذر تنفيذ العملية.",

        "login_required":
            "هذه الخدمة الحكومية تتطلب تسجيل الدخول.",

        "guest_login_instruction":
            "يرجى اختيار الخدمات الحكومية من القائمة الجانبية وتسجيل الدخول باستخدام الرقم المدني.",

        # -------------------------------------------------
        # Service Messages
        # -------------------------------------------------

        "business_created":
            "تم إنشاء السجل التجاري بنجاح.",

        "vehicle_registered":
            "تم تسجيل المركبة بنجاح.",

        "work_permit_renewed":
            "تم تجديد تصريح العمل بنجاح.",

        "license_renewed":
            "تم تجديد رخصة القيادة بنجاح.",

        "appointment_booked":
            "تم حجز الموعد بنجاح.",
    },


    # =====================================================
    # ENGLISH
    # =====================================================

    "en": {

        # -------------------------------------------------
        # General
        # -------------------------------------------------

        "app_title":
            "Oman Government Assistant",

        "app_subtitle":
            "Your digital government services assistant",

        "assistant_title":
            "Oman Government Assistant",

        "welcome":
            "Welcome back 👋",

        "dashboard_subtitle":
            "Your Oman Government Services Dashboard",

        # -------------------------------------------------
        # Sidebar
        # -------------------------------------------------

        "government_ministries":
            "Government Ministries",

        "health":
            "Ministry of Health",

        "commerce":
            "Ministry of Commerce, Industry and Investment Promotion",

        "labour":
            "Ministry of Labour",

        "housing":
            "Ministry of Housing and Urban Planning",

        "rop":
            "Royal Oman Police",

        "transport":
            "Ministry of Transport, Communications and Information Technology",

        "government_services":
            "Government Services",

        "guest_mode":
            "Guest Mode",

        "guest_mode_description":
            "Guest Mode — General government information only",

        "current_mode":
            "Current Mode",

        "switch_guest":
            "Switch to Guest Mode",

        "switch_services":
            "Government Services",

        "logout":
            "Logout",

        "login":
            "Login",

        # -------------------------------------------------
        # Account
        # -------------------------------------------------

        "account_active":
            "Account Active",

        "civil_id":
            "Civil ID",

        "name":
            "Name",

        "governorate":
            "Governorate",

        # -------------------------------------------------
        # Dashboard
        # -------------------------------------------------

        "citizen_information":
            "Citizen Information",

        "my_services":
            "My Government Services",

        "appointments":
            "Appointments",

        "healthcare_appointments":
            "Healthcare appointments",

        "businesses":
            "Businesses",

        "registered_businesses":
            "Registered businesses",

        "work_permits":
            "Work Permits",

        "work_permits_desc":
            "Registered work permits",

        "properties":
            "Properties",

        "registered_properties":
            "Registered properties",

        "vehicles":
            "Vehicles",

        "registered_vehicles":
            "Registered vehicles",

        "driving_license":
            "Driving License",

        "license_status":
            "Driving license status",

        "active":
            "Active",

        "total":
            "Total",

        # -------------------------------------------------
        # Quick Access
        # -------------------------------------------------

        "quick_access":
            "Quick Access",

        "quick_access_subtitle":
            "Access your most frequently used services",

        "view_appointments":
            "View Appointments",

        "view_vehicles":
            "View Vehicles",

        "view_businesses":
            "View Businesses",

        # -------------------------------------------------
        # Status
        # -------------------------------------------------

        "pending":
            "Pending",

        "approved":
            "Approved",

        # -------------------------------------------------
        # Language
        # -------------------------------------------------

        "language":
            "Language",

        "arabic":
            "العربية",

        "english":
            "English",

        # -------------------------------------------------
        # Chat
        # -------------------------------------------------

        "chat_placeholder":
            "Ask about your government services...",

        "guest_chat_placeholder":
            "Ask a general question about government services...",

        "services_chat_placeholder":
            "Ask about your government services...",

        "thinking":
            "Thinking...",

        # -------------------------------------------------
        # Login
        # -------------------------------------------------

        "login_message":
            "Please enter your Civil ID to access your personal government services.",

        "civil_id_placeholder":
            "Enter your 8-digit Civil ID",

        "enter_civil_id":
            "Please enter your Civil ID.",

        "invalid_civil_id":
            "Civil ID must contain 8 digits.",

        "login_success":
            "Login successful.",

        # -------------------------------------------------
        # Sources
        # -------------------------------------------------

        "sources":
            "Sources",

        "page":
            "Page",

        # -------------------------------------------------
        # Errors
        # -------------------------------------------------

        "action_error":
            "Unable to complete the action.",

        "login_required":
            "This government service requires login.",

        "guest_login_instruction":
            "Please select Government Services from the sidebar and login with your Civil ID.",

        # -------------------------------------------------
        # Service Messages
        # -------------------------------------------------

        "business_created":
            "Business created successfully.",

        "vehicle_registered":
            "Vehicle registered successfully.",

        "work_permit_renewed":
            "Work permit renewed successfully.",

        "license_renewed":
            "Driving license renewed successfully.",

        "appointment_booked":
            "Appointment booked successfully.",
    }
}


# =========================================================
# LANGUAGE HELPERS
# =========================================================

def init_language():

    if "language" not in st.session_state:

        # Arabic is the default language
        st.session_state["language"] = "ar"


# =========================================================
# GET CURRENT LANGUAGE
# =========================================================

def get_language():

    init_language()

    return st.session_state["language"]


# =========================================================
# SET LANGUAGE
# =========================================================

def set_language(language):

    if language not in ["ar", "en"]:

        language = "ar"

    st.session_state["language"] = language


# =========================================================
# TRANSLATION
# =========================================================

def t(key):

    language = get_language()

    return TRANSLATIONS.get(
        language,
        TRANSLATIONS["ar"]
    ).get(
        key,
        key
    )


# =========================================================
# CHECK LANGUAGE
# =========================================================

def is_arabic():

    return get_language() == "ar"


