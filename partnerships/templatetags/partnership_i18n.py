# C:\hosting\skillscontinua_hosting\partnerships\templatetags\partnership_i18n.py
import json
import re
from pathlib import Path

from django import template
from django.conf import settings
from django.utils import translation

register = template.Library()

SUPPORTED_PARTNER_LANGS = [
    ("en", "English"),
    ("fr", "Français"),
    ("es", "Español"),
    ("pt", "Português"),
    ("sw", "Kiswahili"),
    ("ar", "العربية"),
    ("ig", "Igbo"),
]
VALID_LANG_CODES = {code for code, _ in SUPPORTED_PARTNER_LANGS}

_CACHE = None
_DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "offline_translations.json"

DOMAIN_GLOSSARY = {
    "fr": {
        "Vocational & Technical Trades": "Métiers professionnels et techniques",
        "Renewable Energy & Power Systems": "Énergies renouvelables et systèmes électriques",
        "Agribusiness, Food Processing & Cold Chain": "Agrobusiness, transformation alimentaire et chaîne du froid",
        "Digital, Telecoms & Smart Infrastructure": "Numérique, télécoms et infrastructures intelligentes",
        "Manufacturing, Heavy Plant & Industrial Safety": "Fabrication, engins lourds et sécurité industrielle",
        "Seeking Sponsor": "Recherche de sponsor",
        "Priority Build": "Développement prioritaire",
        "Live & Enrolling": "En ligne et ouvert",
        "Live": "En ligne",
        "Planned": "Planifié",
        "Available Brand Slot": "Emplacement marque disponible",
        "Distributor Link": "Lien distributeur",
        "All 7+ Languages": "Toutes les 7+ langues",
        "Solar": "Solaire",
        "Installation": "Installation",
        "Maintenance": "Maintenance",
        "Repair": "Réparation",
        "Technician": "Technicien",
        "Operator": "Opérateur",
        "Safety": "Sécurité",
        "Training": "Formation",
        "Certificate": "Certificat",
        "Equipment": "Équipement",
        "Starter Kit": "Kit de démarrage",
        "Hours": "Heures",
        "hrs": "h",
        "Under": "Moins de",
        "Low": "Faible",
        "Medium": "Moyen",
        "High": "Élevé",
    },
    "es": {
        "Vocational & Technical Trades": "Oficios vocacionales y técnicos",
        "Renewable Energy & Power Systems": "Energía renovable y sistemas eléctricos",
        "Agribusiness, Food Processing & Cold Chain": "Agronegocios, procesamiento de alimentos y cadena de frío",
        "Digital, Telecoms & Smart Infrastructure": "Digital, telecomunicaciones e infraestructura inteligente",
        "Manufacturing, Heavy Plant & Industrial Safety": "Manufactura, maquinaria pesada y seguridad industrial",
        "Seeking Sponsor": "Buscando patrocinador",
        "Priority Build": "Desarrollo prioritario",
        "Live & Enrolling": "Activo y abierto",
        "Live": "Activo",
        "Planned": "Planificado",
        "Available Brand Slot": "Espacio de marca disponible",
        "Distributor Link": "Enlace del distribuidor",
        "All 7+ Languages": "Todos los 7+ idiomas",
        "Solar": "Solar",
        "Installation": "Instalación",
        "Maintenance": "Mantenimiento",
        "Repair": "Reparación",
        "Technician": "Técnico",
        "Operator": "Operador",
        "Safety": "Seguridad",
        "Training": "Capacitación",
        "Certificate": "Certificado",
        "Equipment": "Equipo",
        "Starter Kit": "Kit inicial",
        "Hours": "Horas",
        "hrs": "h",
        "Under": "Menos de",
        "Low": "Bajo",
        "Medium": "Medio",
        "High": "Alto",
    },
    "pt": {
        "Vocational & Technical Trades": "Ofícios profissionais e técnicos",
        "Renewable Energy & Power Systems": "Energia renovável e sistemas elétricos",
        "Agribusiness, Food Processing & Cold Chain": "Agronegócio, processamento de alimentos e cadeia do frio",
        "Digital, Telecoms & Smart Infrastructure": "Digital, telecomunicações e infraestrutura inteligente",
        "Manufacturing, Heavy Plant & Industrial Safety": "Manufatura, máquinas pesadas e segurança industrial",
        "Seeking Sponsor": "Buscando patrocinador",
        "Priority Build": "Desenvolvimento prioritário",
        "Live & Enrolling": "Ativo e com inscrições abertas",
        "Live": "Ativo",
        "Planned": "Planejado",
        "Available Brand Slot": "Espaço de marca disponível",
        "Distributor Link": "Link do distribuidor",
        "All 7+ Languages": "Todos os 7+ idiomas",
        "Solar": "Solar",
        "Installation": "Instalação",
        "Maintenance": "Manutenção",
        "Repair": "Reparo",
        "Technician": "Técnico",
        "Operator": "Operador",
        "Safety": "Segurança",
        "Training": "Treinamento",
        "Certificate": "Certificado",
        "Equipment": "Equipamento",
        "Starter Kit": "Kit inicial",
        "Hours": "Horas",
        "hrs": "h",
        "Under": "Abaixo de",
        "Low": "Baixo",
        "Medium": "Médio",
        "High": "Alto",
    },
    "sw": {
        "Vocational & Technical Trades": "Fani za Ufundi na Ujuzi wa Kazi",
        "Renewable Energy & Power Systems": "Nishati Jadidifu na Mifumo ya Umeme",
        "Agribusiness, Food Processing & Cold Chain": "Kilimo Biashara, Usindikaji wa Chakula na Hifadhi Baridi",
        "Digital, Telecoms & Smart Infrastructure": "Teknolojia ya Kidijitali, Mawasiliano na Miundombinu",
        "Manufacturing, Heavy Plant & Industrial Safety": "Uzalishaji Viwandani, Mitambo Mizito na Usalama",
        "Seeking Sponsor": "Inatafuta Mdhamini",
        "Priority Build": "Ujenzi wa Kipaumbele",
        "Live & Enrolling": "Iko Hewani na Inasajili",
        "Live": "Iko Hewani",
        "Planned": "Imepangwa",
        "Available Brand Slot": "Nafasi ya Chapa Inapatikana",
        "Distributor Link": "Kiungo cha Msambazaji",
        "All 7+ Languages": "Lugha Zote 7+",
        "Solar": "Nishati ya Jua (Sola)",
        "Installation": "Ufungaji",
        "Maintenance": "Matengenezo",
        "Repair": "Ukarabati",
        "Technician": "Fundi",
        "Operator": "Mwendeshaji",
        "Safety": "Usalama",
        "Training": "Mafunzo",
        "Certificate": "Cheti",
        "Equipment": "Vifaa",
        "Starter Kit": "Sanduku la Vifaa vya Kuanzia",
        "Hours": "Saa",
        "hrs": "saa",
        "Under": "Chini ya",
        "Low": "Chini",
        "Medium": "Wastani",
        "High": "Juu",
    },
    "ar": {
        "Vocational & Technical Trades": "المهن الحرفية والتقنية",
        "Renewable Energy & Power Systems": "الطاقة المتجددة وأنظمة القدرة الكهربائية",
        "Agribusiness, Food Processing & Cold Chain": "الأعمال الزراعية وتصنيع الأغذية وسلسلة التبريد",
        "Digital, Telecoms & Smart Infrastructure": "التقنية الرقمية والاتصالات والبنية التحتية الذكية",
        "Manufacturing, Heavy Plant & Industrial Safety": "التصنيع والمعدات الثقيلة والسلامة الصناعية",
        "Seeking Sponsor": "مطلوب راعٍ",
        "Priority Build": "تطوير ذو أولوية",
        "Live & Enrolling": "متاح والتسجيل مفتوح",
        "Live": "متاح الآن",
        "Planned": "مخطط له",
        "Available Brand Slot": "مساحة رعاية متاحة للعلامات التجارية",
        "Distributor Link": "رابط الموزع المعتمد",
        "All 7+ Languages": "جميع اللغات السبع+",
        "Solar": "الطاقة الشمسية",
        "Installation": "التركيب",
        "Maintenance": "الصيانة",
        "Repair": "الإصلاح",
        "Technician": "فني",
        "Operator": "مشغل معدات",
        "Safety": "السلامة المهنية",
        "Training": "التدريب",
        "Certificate": "شهادة معتمدة",
        "Equipment": "المعدات",
        "Starter Kit": "حقيبة أدوات البداية",
        "Hours": "ساعات",
        "hrs": "ساعة",
        "Under": "أقل من",
        "Low": "منخفض",
        "Medium": "متوسط",
        "High": "مرتفع",
    },
    "ig": {
        "Vocational & Technical Trades": "Ọrụ Aka na Nka Teknụzụ",
        "Renewable Energy & Power Systems": "Ike Dị Ọcha na Sistemụ Ọkụ Eletrik",
        "Agribusiness, Food Processing & Cold Chain": "Azụmahịa Ugbo, Nhazi Nri na Nchekwa Oyi",
        "Digital, Telecoms & Smart Infrastructure": "Teknụzụ Dijitalụ, Nkwukọrịta na Akụrụngwa Smart",
        "Manufacturing, Heavy Plant & Industrial Safety": "Mmepụta Ụlọ Ọrụ, Igwe Ukwu na Nchekwa Ọrụ",
        "Seeking Sponsor": "Na-achọ Onye Nkwado",
        "Priority Build": "Ọrụ Mbụ Dị Mkpa",
        "Live & Enrolling": "Ọ Dị N'ịntanetị • Ndebanye Aha Emepeela",
        "Live": "Ọ Dị N'ịntanetị",
        "Planned": "E Haziri Maka Ọdịnihu",
        "Available Brand Slot": "Ebe Ngosi Ụlọ Ọrụ Dị N'efu",
        "Distributor Link": "Njikọ Onye Nkesa",
        "All 7+ Languages": "Asụsụ Niile 7+",
        "Solar": "Ike Anyanwụ (Sola)",
        "Installation": "Ntinye Ngwá Ọrụ",
        "Maintenance": "Nlekọta na Ndozi",
        "Repair": "Ndozi Ngwá Ọrụ",
        "Technician": "Ọkachamara Nka",
        "Operator": "Onye Na-arụ Igwe",
        "Safety": "Nchekwa Ọrụ",
        "Training": "Ọzụzụ",
        "Certificate": "Asambodo",
        "Equipment": "Ngwá Ọrụ",
        "Starter Kit": "Igbe Ngwá Ọrụ Mbido",
        "Hours": "Awa",
        "hrs": "awa",
        "Under": "N'okpuru",
        "Low": "Dị Ala",
        "Medium": "Nke Etiti",
        "High": "Dị Elu",
    },
}


def _get_translations() -> dict:
    global _CACHE
    if _CACHE is None:
        if _DATA_FILE.exists():
            try:
                _CACHE = json.loads(_DATA_FILE.read_text(encoding="utf-8"))
            except Exception:
                _CACHE = {}
        else:
            _CACHE = {}
    return _CACHE


def resolve_active_lang(request) -> str:
    requested = (request.GET.get("lang") or "").split("-")[0].lower().strip()
    if requested in VALID_LANG_CODES:
        lang = requested
    else:
        lang = "en"
        for candidate in (
            request.session.get("partnerships_lang"),
            request.COOKIES.get(settings.LANGUAGE_COOKIE_NAME),
            request.COOKIES.get("django_language"),
            translation.get_language(),
        ):
            if candidate:
                code = str(candidate).split("-")[0].lower().strip()
                if code in VALID_LANG_CODES:
                    lang = code
                    break

    request.session["partnerships_lang"] = lang
    request.LANGUAGE_CODE = lang
    translation.activate(lang)
    return lang


def apply_lang_cookie(response, lang_code: str):
    response.set_cookie(
        settings.LANGUAGE_COOKIE_NAME,
        lang_code,
        max_age=365 * 24 * 60 * 60,
        samesite="Lax",
    )
    return response


def _fallback_phrase_translate(text: str, lang: str) -> str:
    glossary = DOMAIN_GLOSSARY.get(lang)
    if not glossary:
        return text
    if text in glossary:
        return glossary[text]
    result = text
    for src in sorted(glossary.keys(), key=len, reverse=True):
        if len(src) < 4:
            continue
        pattern = re.compile(r"\b" + re.escape(src) + r"\b", flags=re.IGNORECASE)
        if pattern.search(result):
            result = pattern.sub(glossary[src], result)
    return result


def translate_text(text: str, lang_code: str | None = None) -> str:
    if text is None:
        return ""
    raw_text = str(text)
    if not raw_text.strip():
        return raw_text

    raw_lang = lang_code or translation.get_language() or "en"
    lang = str(raw_lang).split("-")[0].lower().strip()
    if lang == "en":
        return raw_text

    catalog = _get_translations()
    lang_map = catalog.get(lang)
    if isinstance(lang_map, dict):
        if raw_text in lang_map:
            return lang_map[raw_text]
        stripped = raw_text.strip()
        if stripped in lang_map:
            return lang_map[stripped]

    return _fallback_phrase_translate(raw_text, lang)


@register.simple_tag
def ptrans(text: str, lang_code: str | None = None) -> str:
    return translate_text(text, lang_code)


@register.filter(name="ptrans")
def ptrans_filter(text: str, lang_code: str | None = None) -> str:
    return translate_text(text, lang_code)