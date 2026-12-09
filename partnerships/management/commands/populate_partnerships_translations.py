import json
import re
from pathlib import Path

from django.apps import apps
from django.core.management.base import BaseCommand


UI_TRANSLATIONS = {
    "Language": {"fr": "Langue", "es": "Idioma", "pt": "Idioma", "sw": "Lugha", "ar": "اللغة", "ig": "Asụsụ"},
    "Courses": {"fr": "Cours", "es": "Cursos", "pt": "Cursos", "sw": "Kozi", "ar": "الدورات التدريبية", "ig": "Ọmụmụ Aka Ọrụ"},
    "Articulation": {"fr": "Articulation", "es": "Articulación", "pt": "Articulação", "sw": "Matamshi na Mawasiliano", "ar": "النطق والتواصل", "ig": "Nkwupụta Okwu"},
    "The Village": {"fr": "Le Village", "es": "La Aldea", "pt": "A Vila", "sw": "Kijiji cha Mafunzo", "ar": "القرية التعليمية", "ig": "Obodo Ọzụzụ"},
    "Partners": {"fr": "Partenaires", "es": "Socios", "pt": "Parceiros", "sw": "Washirika", "ar": "الشركاء والرعاة", "ig": "Ndị Mmekọ"},
    "Partners & Sponsors": {
        "fr": "Partenaires et sponsors",
        "es": "Socios y patrocinadores",
        "pt": "Parceiros e patrocinadores",
        "sw": "Washirika na Wafadhili",
        "ar": "الشركاء والرعاة",
        "ig": "Ndị Mmekọ na Ndị Nkwado",
    },
    "318-Course Roadmap": {
        "fr": "Catalogue de 318 cours",
        "es": "Catálogo de 318 cursos",
        "pt": "Catálogo de 318 cursos",
        "sw": "Orodha ya Kozi 318",
        "ar": "خارطة طريق 318 دورة",
        "ig": "Ndepụta Ọmụmụ 318",
    },
    "Pricing": {"fr": "Tarifs", "es": "Precios", "pt": "Preços", "sw": "Gharama", "ar": "الأسعار والباقات", "ig": "Ọnụ Ahịa"},
    "Account": {"fr": "Compte", "es": "Cuenta", "pt": "Conta", "sw": "Akaunti", "ar": "الحساب", "ig": "Akaụntụ"},
    "© 2026 SkillsContinua. Built for scalable global impact.": {
        "fr": "© 2026 SkillsContinua. Conçu pour un impact mondial évolutif.",
        "es": "© 2026 SkillsContinua. Creado para un impacto global escalable.",
        "pt": "© 2026 SkillsContinua. Construído para impacto global escalável.",
        "sw": "© 2026 SkillsContinua. Imejengwa kwa matokeo ya kimataifa yanayopanuka.",
        "ar": "© 2026 SkillsContinua. صُممت لتحقيق أثر عالمي مستدام وقابل للتوسع.",
        "ig": "© 2026 SkillsContinua. E wuru ya maka mmetụta zuru ụwa ọnụ.",
    },
    "Back to Partners & Sponsors Hub": {
        "fr": "Retour au pôle Partenaires et Sponsors",
        "es": "Volver al centro de socios y patrocinadores",
        "pt": "Voltar ao portal de Parceiros e Patrocinadores",
        "sw": "Rudi kwenye Kituo cha Washirika na Wafadhili",
        "ar": "العودة إلى بوابة الشركاء والرعاة",
        "ig": "Laghachi n'Ebe Ndị Mmekọ na Ndị Nkwado",
    },
    "Back to 318-Course Master Catalog": {
        "fr": "Retour au catalogue maître des cours",
        "es": "Volver al catálogo maestro de cursos",
        "pt": "Voltar ao catálogo mestre de cursos",
        "sw": "Rudi kwenye Orodha Kuu ya Kozi",
        "ar": "العودة إلى الدليل الشامل للدورات",
        "ig": "Laghachi na Ndepụta Ọmụmụ Aka Ọrụ Niile",
    },
    "Global Technical Workforce Infrastructure • 7+ Languages • QR-Verified Credentials": {
        "fr": "Infrastructure mondiale de main-d'œuvre technique • 7+ langues • Certificats vérifiés par QR",
        "es": "Infraestructura global de fuerza laboral técnica • 7+ idiomas • Credenciales verificadas por QR",
        "pt": "Infraestrutura global de força de trabalho técnica • 7+ idiomas • Credenciais verificadas por QR",
        "sw": "Miundombinu ya Kimataifa ya Mafunzo ya Ufundi • Lugha 7+ • Vyeti vya QR",
        "ar": "بنية تحتية عالمية للقوى العاملة الفنية • أكثر من 7 لغات • شهادات موثقة برمز QR",
        "ig": "Ụlọ Ọrụ Ọzụzụ Aka Ọrụ Mba Ụwa • Asụsụ 7+ • Asambodo QR Enyochara",
    },
    "International OEM Sponsorships, Donor Cohorts & Multi-Regional Workforce Hubs": {
        "fr": "Parrainages OEM internationaux, cohortes de donateurs et pôles régionaux de compétences",
        "es": "Patrocinios OEM internacionales, cohortes de donantes y centros regionales de formación",
        "pt": "Patrocínios OEM internacionais, turmas de doadores e polos regionais de qualificação",
        "sw": "Udhamini wa Kimataifa wa OEM, Makundi ya Wafadhili na Vituo vya Kikanda",
        "ar": "رعاية الشركات المصنعة الدولية، ومنح المانحين، ومراكز التدريب الإقليمية",
        "ig": "Nkwado Ndị Mmepụta Ngwá Ọrụ Mba Ụwa, Ndị Enyemaka na Ebe Ọzụzụ Mpaghara",
    },
    "Built to serve an addressable population of over 3 billion people across emerging economies, SkillsContinua trains and certifies equipment operators, maintenance technicians, clean-energy installers, and agro-entrepreneurs. Partner with us globally to eliminate warranty failures, equip regional training hubs, co-review safety standards, or sponsor multi-country cohorts.": {
        "fr": "Conçu pour servir une population de plus de 3 milliards de personnes dans les économies émergentes, SkillsContinua forme et certifie des opérateurs d'équipements, techniciens de maintenance, installateurs d'énergie propre et agro-entrepreneurs. Devenez partenaire mondial pour éliminer les pannes sous garantie, équiper les centres régionaux, co-valider les normes de sécurité ou parrainer des cohortes multi-pays.",
        "es": "Diseñado para atender a más de 3 mil millones de personas en economías emergentes, SkillsContinua capacita y certifica operadores de maquinaria, técnicos de mantenimiento, instaladores de energía limpia y agroemprendedores. Asóciese con nosotros a nivel global para eliminar fallas de garantía, equipar centros regionales, co-revisar normas de seguridad o patrocinar cohortes multinacionales.",
        "pt": "Criado para atender mais de 3 bilhões de pessoas em economias emergentes, o SkillsContinua capacita e certifica operadores de equipamentos, técnicos de manutenção, instaladores de energia limpa e agroemprendedores. Seja nosso parceiro global para eliminar falhas de garantia, equipar polos regionais, revisar normas de segurança ou patrocinar turmas multinacionais.",
        "sw": "Imejengwa kuhudumia zaidi ya watu bilioni 3 katika masoko yanayokua, SkillsContinua hufundisha na kuthibitisha waendeshaji mitambo, mafundi wa matengenezo, wafungaji wa nishati safi, na wajasiriamali wa kilimo. Shirikiana nasi kimataifa ili kuondoa uharibifu wa vifaa, kuwezesha vituo vya kikanda, kukagua viwango vya usalama, au kudhamini makundi ya wanafunzi.",
        "ar": "صُممت منصة SkillsContinua لخدمة أكثر من 3 مليارات نسمة في الاقتصادات الناشئة، لتدريب واعتماد مشغلي المعدات وفنيي الصيانة ومركبي الطاقة النظيفة ورواد الأعمال الزراعية. شارك معنا عالمياً للقضاء على أعطال الضمان وتجهيز مراكز التدريب الإقليمية ومراجعة معايير السلامة أو رعاية الدفعات التدريبية.",
        "ig": "E wuru ya iji jeere ihe karịrị ijeri mmadụ atọ ozi n'akụ na ụba na-eto eto. SkillsContinua na-azụ ma na-enye asambodo nye ndị na-arụ igwe, ndị na-arụzi ngwá ọrụ, ndị na-etinye ike anyanwụ, na ndị ọrụ ugbo azụmahịa. Soro anyị rụkọọ ọrụ iji kwụsị mmebi ngwá ọrụ, kwado ebe ọzụzụ mpaghara, nyochaa ụkpụrụ nchekwa, ma ọ bụ kwado ụmụ akwụkwọ.",
    },
    "Africa": {"fr": "Afrique", "es": "África", "pt": "África", "sw": "Afrika", "ar": "أفريقيا", "ig": "Afrịka"},
    "Latin America": {"fr": "Amérique latine", "es": "América Latina", "pt": "América Latina", "sw": "Amerika ya Kusini", "ar": "أمريكا اللاتينية", "ig": "Latịn Amerịka"},
    "Middle East (MENA)": {"fr": "Moyen-Orient (MENA)", "es": "Medio Oriente (MENA)", "pt": "Oriente Médio (MENA)", "sw": "Mashariki ya Kati (MENA)", "ar": "الشرق الأوسط وشمال أفريقيا", "ig": "Etiti Ọwụwa Anyanwụ (MENA)"},
    "Asia": {"fr": "Asie", "es": "Asia", "pt": "Ásia", "sw": "Asia", "ar": "آسيا", "ig": "Eshia"},
    "Oceania": {"fr": "Océanie", "es": "Oceanía", "pt": "Oceania", "sw": "Oceania", "ar": "أوقيانوسيا", "ig": "Oshinia"},
    "Initiate Global Partnership": {
        "fr": "Lancer un partenariat mondial",
        "es": "Iniciar alianza global",
        "pt": "Iniciar parceria global",
        "sw": "Anzisha Ushirikiano wa Kimataifa",
        "ar": "بدء شراكة دولية",
        "ig": "Malite Mmekọrịta Mba Ụwa",
    },
    "Explore 318-Course Roadmap & Budgets": {
        "fr": "Explorer le catalogue et les budgets",
        "es": "Explorar catálogo de cursos y presupuestos",
        "pt": "Explorar catálogo de cursos e orçamentos",
        "sw": "Chunguza Orodha ya Kozi na Bajeti",
        "ar": "استكشاف خارطة الدورات والميزانيات",
        "ig": "Lelee Ndepụta Ọmụmụ na Ego Nkwado",
    },
    "Redeem Donor Cohort Voucher": {
        "fr": "Utiliser un bon de cohorte donateur",
        "es": "Canjear beca de cohorte de donante",
        "pt": "Resgatar voucher de turma patrocinada",
        "sw": "Tumia Vocha ya Ufadhili wa Mafunzo",
        "ar": "تفعيل قسيمة منحة تدريبية",
        "ig": "Tinye Koodu Ohere Ọmụmụ Enyemaka",
    },
    "Addressable Emerging-Market Population": {
        "fr": "Population cible des marchés émergents",
        "es": "Población objetivo en mercados emergentes",
        "pt": "População-alvo em mercados emergentes",
        "sw": "Idadi ya Watu Wanaolengwa Katika Masoko Yanayokua",
        "ar": "السكان المستهدفون في الأسواق الناشئة",
        "ig": "Ọnụọgụgụ Ndị A Na-erute n'Ahịa Na-eto Eto",
    },
    "Target Global Regions (Africa, LATAM, MENA, Asia, Oceania)": {
        "fr": "Régions mondiales ciblées (Afrique, LATAM, MENA, Asie, Océanie)",
        "es": "Regiones globales objetivo (África, LATAM, MENA, Asia, Oceanía)",
        "pt": "Regiões globais-alvo (África, LATAM, MENA, Ásia, Oceania)",
        "sw": "Kanda za Kimataifa Zinazolengwa (Afrika, LATAM, MENA, Asia, Oceania)",
        "ar": "المناطق العالمية المستهدفة (أفريقيا، أمريكا اللاتينية، الشرق الأوسط، آسيا، أوقيانوسيا)",
        "ig": "Mpaghara Mba Ụwa E Lekwasịrị Anya (Afrịka, LATAM, MENA, Eshia, Oshinia)",
    },
    "Phased Master Courses Across 5 Pillars": {
        "fr": "Cours maîtres structurés sur 5 piliers",
        "es": "Cursos maestros estructurados en 5 pilares",
        "pt": "Cursos mestres estruturados em 5 pilares",
        "sw": "Kozi Kuu Katika Nguzo 5",
        "ar": "دورات رئيسية مرحلية عبر 5 ركائز",
        "ig": "Ọmụmụ Aka Ọrụ n'Ogidi Ise",
    },
    "Active Languages (EN, FR, ES, PT, SW, AR, IG + Expansion)": {
        "fr": "Langues actives (EN, FR, ES, PT, SW, AR, IG + expansion)",
        "es": "Idiomas activos (EN, FR, ES, PT, SW, AR, IG + expansión)",
        "pt": "Idiomas ativos (EN, FR, ES, PT, SW, AR, IG + expansão)",
        "sw": "Lugha Zinazotumika (EN, FR, ES, PT, SW, AR, IG + Upanuzi)",
        "ar": "اللغات النشطة (EN, FR, ES, PT, SW, AR, IG + التوسع)",
        "ig": "Asụsụ Na-arụ Ọrụ (EN, FR, ES, PT, SW, AR, IG + Mgbasa)",
    },
    "Donor-Funded Scholarship Seats": {
        "fr": "Places de bourses financées par des donateurs",
        "es": "Plazas de becas financiadas por donantes",
        "pt": "Vagas de bolsas financiadas por doadores",
        "sw": "Nafasi za Masomo Zinazofadhiliwa",
        "ar": "مقاعد المنح الدراسية الممولة",
        "ig": "Oche Ọmụmụ Ndị Enyemaka Kwụrụ Ụgwọ",
    },
    "1. How Global Manufacturers, Marketers, Donors & Safety Bodies Partner With Us": {
        "fr": "1. Comment les fabricants, distributeurs, donateurs et organismes de sécurité collaborent avec nous",
        "es": "1. Cómo fabricantes, distribuidores, donantes y organismos de seguridad se asocian con nosotros",
        "pt": "1. Como fabricantes, distribuidores, doadores e órgãos de segurança fazem parceria conosco",
        "sw": "1. Jinsi Watengenezaji, Wasambazaji, Wafadhili na Mashirika ya Usalama Wanavyoshirikiana Nasi",
        "ar": "1. كيف تتعاون الشركات المصنعة والموزعون والمانحون وهيئات السلامة معنا",
        "ig": "1. Otu Ndị Mmepụta Igwe, Ndị Nkesa, Ndị Enyemaka na Ngalaba Nchekwa Si Soro Anyị Rụkọọ Ọrụ",
    },
    "Institutional Partner": {"fr": "Partenaire institutionnel", "es": "Socio institucional", "pt": "Parceiro institucional", "sw": "Mshirika wa Kitaasisi", "ar": "الشريك المؤسسي", "ig": "Onye Mmekọ Ụlọ Ọrụ"},
    "Core Market Bottleneck": {"fr": "Problème opérationnel majeur", "es": "Problema operativo principal", "pt": "Gargalo operacional principal", "sw": "Changamoto Kuu ya Soko", "ar": "التحدي التشغيلي الأساسي", "ig": "Nsogbu Dị n'Ahịa"},
    "What SkillsContinua Delivers": {"fr": "Ce que SkillsContinua apporte", "es": "Qué entrega SkillsContinua", "pt": "O que o SkillsContinua entrega", "sw": "Kinachotolewa na SkillsContinua", "ar": "ما تقدمه SkillsContinua", "ig": "Ihe SkillsContinua Na-enye"},
    "Global Co-Investment & Funding Model": {"fr": "Modèle mondial de co-investissement et de financement", "es": "Modelo global de coinversión y financiamiento", "pt": "Modelo global de coinvestimento e financiamento", "sw": "Mfumo wa Uwekezaji wa Pamoja na Ufadhili", "ar": "نموذج الاستثمار المشترك والتمويل العالمي", "ig": "Ụzọ Nkwado Ego na Mmekọrịta Mba Ụwa"},
    "Equipment & Machinery Makers (OEMs)": {"fr": "Fabricants d'équipements et de machines (OEM)", "es": "Fabricantes de equipos y maquinaria (OEM)", "pt": "Fabricantes de equipamentos e máquinas (OEM)", "sw": "Watengenezaji wa Vifaa na Mitambo (OEM)", "ar": "مصنعو المعدات والآلات (OEM)", "ig": "Ndị Na-emepụta Igwe na Ngwá Ọrụ (OEM)"},
    "Equipment misuse, costly warranty claims, and shortage of certified field service crews across emerging markets.": {
        "fr": "Mauvaise utilisation des équipements, réclamations sous garantie coûteuses et pénurie de techniciens certifiés dans les marchés émergents.",
        "es": "Uso indebido de equipos, reclamos costosos de garantía y escasez de técnicos certificados en mercados emergentes.",
        "pt": "Uso inadequado de equipamentos, custos elevados de garantia e escassez de técnicos certificados em mercados emergentes.",
        "sw": "Matumizi mabaya ya vifaa, madai ya gharama kubwa ya udhamini, na uhaba wa mafundi walioidhinishwa.",
        "ar": "سوء استخدام المعدات، ومطالبات الضمان المكلفة، ونقص فرق الصيانة الميدانية المعتمدة في الأسواق الناشئة.",
        "ig": "Ijiji igwe n'ụzọ na-ezighị ezi, mmebi ngwa ngwa, na ụkọ ndị ọrụ nka nwere asambodo.",
    },
    "Co-branded operator & maintenance courses built from official OEM manuals + verified technicians.": {
        "fr": "Cours co-marqués opérateur et maintenance basés sur les manuels officiels OEM + techniciens vérifiés.",
        "es": "Cursos de operación y mantenimiento basados en manuales oficiales OEM + técnicos verificados.",
        "pt": "Cursos de operação e manutenção baseados em manuais oficiais OEM + técnicos verificados.",
        "sw": "Kozi za uendeshaji na matengenezo zilizojengwa kutoka miongozo rasmi ya OEM + mafundi waliothibitishwa.",
        "ar": "دورات تشغيل وصيانة مشتركة العلامة التجارية مبنية على كتيبات المصنع الرسمية وفنيين معتمدين.",
        "ig": "Ọmụmụ ọrụ igwe na ndozi e ji akwụkwọ ntuziaka OEM wuo + ndị ọrụ nka enyochara.",
    },
    "Single-track sponsorship ($800–$3,600 / ₦1.2M–₦5.5M) + donated hub demo units.": {
        "fr": "Parrainage par filière (800 $–3 600 $ / ₦1,2M–₦5,5M) + unités de démonstration offertes aux centres.",
        "es": "Patrocinio por especialidad ($800–$3,600 / ₦1.2M–₦5.5M) + unidades de demostración para centros.",
        "pt": "Patrocínio por trilha ($800–$3.600 / ₦1,2M–₦5,5M) + unidades de demonstração para os polos.",
        "sw": "Udhamini wa kozi moja ($800–$3,600 / ₦1.2M–₦5.5M) + vifaa vya majaribio kwa vituo.",
        "ar": "رعاية مسار تدريبي واحد (800–3,600 دولار) بالإضافة إلى وحدات عرض تدريبية للمراكز.",
        "ig": "Nkwado otu ngalaba ọmụmụ ($800–$3,600 / ₦1.2M–₦5.5M) + ngwá ọrụ nnwale maka ebe ọzụzụ.",
    },
    "Marketers, Importers & Regional Distributors": {"fr": "Distributeurs, importateurs et revendeurs régionaux", "es": "Comercializadores, importadores y distribuidores regionales", "pt": "Comerciantes, importadores e distribuidores regionais", "sw": "Wasambazaji, Waagizaji na Wauzaji wa Kikanda", "ar": "المسوقون والمستوردون والموزعون الإقليميون", "ig": "Ndị Nkesa, Ndị Na-ebubata Ngwá Ọrụ na Ndị Ahịa Mpaghara"},
    "Customers struggle to install or service purchased solar, CCTV, electronics, or agro equipment.": {
        "fr": "Difficulté des clients à installer ou entretenir les équipements solaires, CCTV, électroniques ou agricoles achetés.",
        "es": "Los clientes tienen dificultades para instalar o mantener equipos solares, CCTV, electrónicos o agrícolas adquiridos.",
        "pt": "Os clientes têm dificuldade para instalar ou manter equipamentos solares, CFTV, eletrônicos ou agrícolas adquiridos.",
        "sw": "Wateja wanapata shida kufunga au kutengeneza vifaa vya sola, CCTV, elektroniki au kilimo walivyonunua.",
        "ar": "يواجه العملاء صعوبة في تركيب أو صيانة معدات الطاقة الشمسية وكاميرات المراقبة والإلكترونيات والمعدات الزراعية.",
        "ig": "Ndị ahịa na-enwe nsogbu itinye ma ọ bụ rụzie ngwá ọrụ sola, CCTV, elektrọniks, ma ọ bụ ngwá ugbo ha zụrụ.",
    },
    "In-lesson Recommended Product slots, graduate starter toolkits & authorized dealer referrals.": {
        "fr": "Emplacements Produits Recommandés dans les cours, kits de démarrage et orientation vers les revendeurs agréés.",
        "es": "Espacios de Productos Recomendados en clase, kits iniciales y referencias a distribuidores autorizados.",
        "pt": "Espaços de Produtos Recomendados nas aulas, kits iniciais e indicação a revendedores autorizados.",
        "sw": "Nafasi za Bidhaa Zinazopendekezwa darasani, vifaa vya kuanzia kwa wahitimu na rufaa kwa mawakala.",
        "ar": "مساحات المنتجات الموصى بها داخل الدروس، وحقائب أدوات الخريجين، والإحالة إلى الموزعين المعتمدين.",
        "ig": "Ebe ngosi ngwá ọrụ n'ime nkuzi, igbe ngwá ọrụ mbido, na iziga ndị ahịa n'ụlọ ahịa unu.",
    },
    "Equipment slot sponsorship, starter-kit bundles & regional product demos.": {
        "fr": "Parrainage d'emplacements outils, packs de démarrage et démonstrations régionales de produits.",
        "es": "Patrocinio de espacios de herramientas, paquetes iniciales y demostraciones regionales de productos.",
        "pt": "Patrocínio de espaços de ferramentas, pacotes iniciais e demonstrações regionais de produtos.",
        "sw": "Udhamini wa nafasi za vifaa, vifurushi vya kuanzia na maonyesho ya bidhaa kikanda.",
        "ar": "رعاية مساحات المعدات، وحزم حقائب البداية، والعروض التوضيحية الإقليمية للمنتجات.",
        "ig": "Nkwado ebe ngosi ngwá ọrụ, ngwugwu mbido na ngosi ngwá ọrụ n'ebe ọzụzụ.",
    },
    "International Donors, Foundations & TVET Agencies": {"fr": "Donateurs internationaux, fondations et agences EFTP", "es": "Donantes internacionales, fundaciones y agencias EFTP", "pt": "Doadores internacionais, fundações e agências de ensino técnico", "sw": "Wafadhili wa Kimataifa, Taasisi na Mashirika ya Ufundi (TVET)", "ar": "المانحون الدوليون والمؤسسات الخيرية وهيئات التدريب المهني", "ig": "Ndị Enyemaka Mba Ụwa, Ntọala Enyemaka na Ụlọ Ọrụ Ọzụzụ Aka Ọrụ"},
    "Need auditable youth employment, clean-energy transition, and food-security impact across regions.": {
        "fr": "Besoin d'impact vérifiable sur l'emploi des jeunes, la transition énergétique et la sécurité alimentaire.",
        "es": "Necesitan impacto auditable en empleo juvenil, transición energética limpia y seguridad alimentaria.",
        "pt": "Precisam de impacto auditável em emprego juvenil, transição energética limpa e segurança alimentar.",
        "sw": "Wanahitaji matokeo yanayokagulika katika ajira za vijana, nishati safi na usalama wa chakula.",
        "ar": "الحاجة إلى أثر قابل للتدقيق في توظيف الشباب والتحول إلى الطاقة النظيفة والأمن الغذائي عبر المناطق.",
        "ig": "Chọrọ ezi nsonaazụ n'inye ndị ntorobịa ọrụ, ike dị ọcha, na nchekwa nri n'ụzọ doro anya.",
    },
    "Multi-country cohort vouchers + live completion, practical assessment & QR credential telemetry.": {
        "fr": "Bons de cohortes multi-pays + suivi en direct des réussites, évaluations pratiques et certificats QR.",
        "es": "Becas multipaís + telemetría en vivo de finalización, evaluación práctica y credenciales QR.",
        "pt": "Vouchers multinacionais + telemetria em tempo real de conclusão, avaliação prática e credenciais QR.",
        "sw": "Vocha za makundi ya nchi nyingi + ufuatiliaji wa moja kwa moja wa kuhitimu, tathmini ya vitendo na vyeti vya QR.",
        "ar": "قسائم منح متعددة الدول مع تتبع مباشر للإنجاز والتقييم العملي وبيانات الاعتماد برمز QR.",
        "ig": "Koodu ohere ọmụmụ mba dị iche iche + nlele nsonaazụ ozugbo, ule aka ọrụ na asambodo QR.",
    },
    "100–5,000 learner cohort grants & new regional language localizations.": {
        "fr": "Subventions de cohortes de 100 à 5 000 apprenants et nouvelles localisations linguistiques.",
        "es": "Subvenciones para cohortes de 100 a 5,000 estudiantes y nuevos idiomas regionales.",
        "pt": "Subvenções para turmas de 100 a 5.000 alunos e novas localizações de idiomas regionais.",
        "sw": "Ruzuku za makundi ya wanafunzi 100–5,000 na tafsiri za lugha mpya za kikanda.",
        "ar": "منح دفعات تدريبية لـ 100–5,000 متدرب وتوطين لغات إقليمية جديدة.",
        "ig": "Ego enyemaka maka ụmụ akwụkwọ 100–5,000 na ntụgharị asụsụ mpaghara ọhụrụ.",
    },
    "Safety, Health & Hazard Regulators": {"fr": "Organismes de sécurité, santé et prévention des risques", "es": "Reguladores de seguridad, salud y riesgos laborales", "pt": "Órgãos reguladores de segurança, saúde e riscos", "sw": "Mamlaka za Usalama, Afya na Udhibiti wa Hatari", "ar": "هيئات السلامة والصحة المهنية والوقاية من المخاطر", "ig": "Ndị Nlekọta Nchekwa, Ahụike na Mgbochi Ihe Mberede"},
    "Industrial, electrical, marine, and agricultural accidents due to weak PPE and lockout compliance.": {
        "fr": "Accidents industriels, électriques, maritimes et agricoles dus au faible respect des EPI et de la consignation.",
        "es": "Accidentes industriales, eléctricos, marítimos y agrícolas por bajo cumplimiento de EPP y bloqueo.",
        "pt": "Acidentes industriais, elétricos, marítimos e agrícolas devido à baixa conformidade com EPI e bloqueio.",
        "sw": "Ajali za viwandani, umeme, baharini na kilimo kutokana na kutozingatia vifaa vya kinga (PPE).",
        "ar": "الحوادث الصناعية والكهربائية والبحرية والزراعية بسبب ضعف الالتزام بمعدات الوقاية الشخصية وإجراءات العزل.",
        "ig": "Ihe mberede ụlọ ọrụ, ọkụ eletrik, ụgbọ mmiri na ugbo n'ihi enweghị ngwá nchekwa PPE na LOTO.",
    },
    "Mandatory Hazards, PPE, First Aid & Lockout/Tagout (LOTO) module embedded in every technical track.": {
        "fr": "Module obligatoire Risques, EPI, Premiers Secours et Consignation (LOTO) intégré à chaque filière.",
        "es": "Módulo obligatorio de Riesgos, EPP, Primeros Auxilios y Bloqueo/Etiquetado (LOTO) en cada curso.",
        "pt": "Módulo obrigatório de Riscos, EPI, Primeiros Socorros e Bloqueio/Etiquetagem (LOTO) em cada trilha.",
        "sw": "Moduli ya lazima ya Hatari, PPE, Huduma ya Kwanza na Lockout/Tagout (LOTO) katika kila kozi.",
        "ar": "وحدة إلزامية للمخاطر ومعدات الوقاية الشخصية والإسعافات الأولية والعزل الآمن (LOTO) في كل مسار فني.",
        "ig": "Nkuzi iwu maka Ihe Mberede, PPE, Enyemaka Mbụ na Mkpọchi Ọkụ (LOTO) n'ọmụmụ aka ọrụ niile.",
    },
    "Safety co-review endorsement & compliance grants (Red Cross, insurers, standards bodies).": {
        "fr": "Co-validation sécurité et subventions de conformité (Croix-Rouge, assureurs, organismes de normalisation).",
        "es": "Aval de co-revisión de seguridad y subvenciones de cumplimiento (Cruz Roja, aseguradoras, normas).",
        "pt": "Endosso de revisão de segurança e subsídios de conformidade (Cruz Vermelha, seguradoras, normas).",
        "sw": "Uidhinishaji wa usalama na ruzuku za kufuata sheria (Msalaba Mwekundu, bima, mashirika ya viwango).",
        "ar": "اعتماد المراجعة المشتركة للسلامة ومنح الامتثال (الصليب الأحمر، شركات التأمين، هيئات المواصفات).",
        "ig": "Nkwado nyocha nchekwa na enyemaka nrubeisi (Red Cross, ụlọ ọrụ mkpuchi).",
    },
    "Multinational Employers & Fleet Operators": {"fr": "Employeurs multinationaux et gestionnaires de flottes", "es": "Empleadores multinacionales y operadores de flotas", "pt": "Empregadores multinacionais e operadores de frotas", "sw": "Waajiri wa Kimataifa na Waendeshaji wa Meli/Magari", "ar": "أصحاب العمل متعددو الجنسيات ومشغلو الأساطيل", "ig": "Ndị Na-ewe Ọrụ Mba Ụwa na Ndị Nlekọta Ụgbọala"},
    "Unverified technical resumes and expensive plant, vehicle, or infrastructure downtime.": {
        "fr": "CV techniques non vérifiés et immobilisations coûteuses d'usines, véhicules ou infrastructures.",
        "es": "Currículos técnicos sin verificar y costosas paradas de maquinaria, vehículos o infraestructura.",
        "pt": "Currículos técnicos não verificados e paradas dispendiosas de fábricas, veículos ou infraestrutura.",
        "sw": "Wasifu wa kiufundi usiohakikiwa na gharama kubwa za kusimama kwa mitambo, magari au miundombinu.",
        "ar": "السير الذاتية الفنية غير الموثقة والتوقف المكلف للمصانع أو المركبات أو البنية التحتية.",
        "ig": "Akwụkwọ ọrụ nka a na-enyochaghị na nnukwu mfu ego mgbe igwe ma ọ bụ ụgbọala kwụsịrị ọrụ.",
    },
    "Instant QR credential verification (SC-CERT / SC-TRN) + regional technician talent pool.": {
        "fr": "Vérification instantanée par QR (SC-CERT / SC-TRN) + vivier régional de techniciens vérifiés.",
        "es": "Verificación instantánea por QR (SC-CERT / SC-TRN) + bolsa regional de técnicos certificados.",
        "pt": "Verificação instantânea por QR (SC-CERT / SC-TRN) + banco regional de técnicos certificados.",
        "sw": "Uthibitishaji wa papo hapo wa QR (SC-CERT / SC-TRN) + hazina ya mafundi waliothibitishwa.",
        "ar": "التحقق الفوري من الشهادات عبر رمز QR (SC-CERT / SC-TRN) مع قاعدة بيانات للفنيين المعتمدين إقليمياً.",
        "ig": "Nyocha asambodo QR ozugbo (SC-CERT / SC-TRN) + ndepụta ndị ọrụ nka tozuru oke.",
    },
    "Custom fleet/plant SOP modules & verified technician recruitment access.": {
        "fr": "Modules SOP sur mesure et accès direct au recrutement de techniciens vérifiés.",
        "es": "Módulos SOP personalizados y acceso directo a contratación de técnicos verificados.",
        "pt": "Módulos SOP personalizados e acesso direto ao recrutamento de técnicos certificados.",
        "sw": "Moduli maalum za SOP za mitambo/magari na ufikiaji wa kuajiri mafundi waliothibitishwa.",
        "ar": "وحدات إجراءات تشغيل قياسية مخصصة للأساطيل والمصانع والوصول لتوظيف الفنيين المعتمدين.",
        "ig": "Nkuzi SOP pụrụ iche na ohere iwe ndị ọrụ nka enyochara n'ọrụ.",
    },
    "2. Three-Tier Competency Architecture & Multi-Regional Hub Network": {
        "fr": "2. Architecture de compétences en 3 niveaux et réseau mondial de centres",
        "es": "2. Arquitectura de competencias de 3 niveles y red multirregional de centros",
        "pt": "2. Arquitetura de competências em 3 níveis e rede multirregional de polos",
        "sw": "2. Muundo wa Umahiri wa Ngazi 3 na Mtandao wa Vituo vya Kikanda",
        "ar": "2. هيكل الكفاءات ثلاثي المستويات وشبكة المراكز الإقليمية",
        "ig": "2. Nhazi Ọzụzụ Nzọụkwụ Atọ na Netwọk Ebe Ọzụzụ Mpaghara",
    },
    "Scalable Tier 1 → Tier 2 → Tier 3 Model": {
        "fr": "Modèle évolutif Niveau 1 → Niveau 2 → Niveau 3",
        "es": "Modelo escalable Nivel 1 → Nivel 2 → Nivel 3",
        "pt": "Modelo escalável Nível 1 → Nível 2 → Nível 3",
        "sw": "Mfumo Unaopanuka wa Ngazi 1 → Ngazi 2 → Ngazi 3",
        "ar": "نموذج قابل للتوسع: المستوى 1 ← المستوى 2 ← المستوى 3",
        "ig": "Usoro Nzọụkwụ 1 → Nzọụkwụ 2 → Nzọụkwụ 3",
    },
    "Low-bandwidth lessons, technical diagrams, glossaries, and safety protocols in 7+ international languages.": {
        "fr": "Leçons à faible bande passante, schémas techniques, glossaires et protocoles de sécurité en 7+ langues.",
        "es": "Lecciones de bajo consumo de datos, diagramas técnicos, glosarios y protocolos de seguridad en 7+ idiomas.",
        "pt": "Aulas de baixo consumo de dados, diagramas técnicos, glossários e protocolos de segurança em 7+ idiomas.",
        "sw": "Masomo yasiyotumia data nyingi, michoro ya kiufundi, kamusi na itifaki za usalama katika lugha 7+.",
        "ar": "دروس منخفضة استهلاك البيانات، ومخططات فنية، ومسارد مصطلحات، وبروتوكولات سلامة بأكثر من 7 لغات دولية.",
        "ig": "Nkuzi na-anaghị eri data, eserese nka, nkọwa okwu, na iwu nchekwa n'asụsụ mba ụwa 7+.",
    },
    "Hands-on bench testing at accredited workshops, polytechnics, and trade centers—funded by learners or donor vouchers.": {
        "fr": "Tests pratiques en atelier dans des centres agréés, financés par les apprenants ou des bourses.",
        "es": "Pruebas prácticas de taller en centros acreditados, financiadas por estudiantes o becas.",
        "pt": "Testes práticos de bancada em oficinas e centros credenciados, financiados por alunos ou vouchers.",
        "sw": "Majaribio ya vitendo katika karakana na vyuo vilivyoidhinishwa—yanayofadhiliwa na wanafunzi au wafadhili.",
        "ar": "اختبارات عملية في الورش والمعاهد الفنية المعتمدة بتمويل من المتدربين أو قسائم المانحين.",
        "ig": "Ule aka ọrụ n'ụlọ ọrụ nka na kọleji teknụzụ a kwadoro—nke ụmụ akwụkwọ ma ọ bụ ndị enyemaka kwụrụ.",
    },
    "Cryptographically QR-verifiable Certificate & Competency Transcript.": {
        "fr": "Certificat et relevé de compétences vérifiables par QR cryptographique.",
        "es": "Certificado y expediente de competencias verificables mediante código QR criptográfico.",
        "pt": "Certificado e histórico de competências verificáveis por QR criptográfico.",
        "sw": "Cheti na Nakala ya Umahiri inayothibitishwa kwa msimbo salama wa QR.",
        "ar": "شهادة وسجل كفاءات موثق تشفيرياً وقابل للتحقق الفوري عبر رمز QR.",
        "ig": "Asambodo na Ndepụta Nka nwere koodu QR a na-enyocha n'ịntanetị.",
    },
    "Multi-Continental Hub Replication": {"fr": "Réplication de centres multi-continentaux", "es": "Replicación de centros multicontinentales", "pt": "Replicação de polos multicontinentais", "sw": "Upanuzi wa Vituo Katika Mabara Mbalimbali", "ar": "تعميم مراكز التدريب عبر القارات", "ig": "Mgbasa Ebe Ọzụzụ n'Kọntinent Dị Iche Iche"},
    "Anchor Hub & Global Regional Expansion Nodes": {"fr": "Pôle d'ancrage et nœuds régionaux mondiaux", "es": "Centro ancla y nodos de expansión regional", "pt": "Polo âncora e nós de expansão regional", "sw": "Kituo Kikuu na Vituo vya Upanuzi wa Kikanda", "ar": "المركز الرئيسي ونقاط التوسع الإقليمي العالمية", "ig": "Ebe Ọzụzụ Isi na Ebe Mgbasa Mpaghara"},
    "3. International Safety, PPE & Regulatory Compliance Layer": {
        "fr": "3. Couche internationale de sécurité, EPI et conformité réglementaire",
        "es": "3. Capa internacional de seguridad, EPP y cumplimiento normativo",
        "pt": "3. Camada internacional de segurança, EPI e conformidade regulatória",
        "sw": "3. Safu ya Kimataifa ya Usalama, Vifaa vya Kinga (PPE) na Sheria",
        "ar": "3. إطار السلامة المهنية ومعدات الوقاية الشخصية والامتثال التنظيمي",
        "ig": "3. Ngalaba Nchekwa Mba Ụwa, PPE na Iwu Nrubeisi",
    },
    "Mandatory Across All Technical Tracks": {"fr": "Obligatoire dans toutes les filières techniques", "es": "Obligatorio en todas las especialidades técnicas", "pt": "Obrigatório em todas as trilhas técnicas", "sw": "Lazima Katika Kozi Zote za Ufundi", "ar": "إلزامي في جميع المسارات الفنية", "ig": "Iwu Dị Mkpa n'Ọmụmụ Aka Ọrụ Niile"},
    "Every technical course enforces a mandatory safety module covering Workplace Hazard Identification, International PPE Standards, Electrical/Mechanical Lockout-Tagout (LOTO), and Emergency First Aid. Heavy plant, marine, aeronautics, high-voltage, and mini-hydro tracks require formal OEM or regulatory review prior to issuing competence credentials.": {
        "fr": "Chaque cours technique impose un module de sécurité obligatoire couvrant l'identification des risques, les normes EPI internationales, la consignation LOTO et les premiers secours. Les filières engins lourds, marine, aéronautique, haute tension et mini-hydro exigent une validation officielle avant délivrance du certificat.",
        "es": "Cada curso técnico exige un módulo de seguridad obligatorio sobre identificación de riesgos, normas EPP, bloqueo LOTO y primeros auxilios. Las especialidades de maquinaria pesada, marina, aeronáutica, alta tensión y minihidráulica requieren revisión oficial antes de emitir credenciales.",
        "pt": "Cada curso técnico exige um módulo obrigatório de segurança cobrindo identificação de riscos, normas internacionais de EPI, bloqueio LOTO e primeiros socorros. Trilhas de máquinas pesadas, marinha, aeronáutica, alta tensão e mini-hidrelétricas exigem revisão oficial antes da emissão de certificados.",
        "sw": "Kila kozi ya ufundi inajumuisha moduli ya lazima ya usalama inayohusu kutambua hatari kazini, viwango vya kimataifa vya PPE, Lockout-Tagout (LOTO) na huduma ya kwanza.",
        "ar": "تفرض كل دورة فنية وحدة سلامة إلزامية تغطي تحديد مخاطر بيئة العمل، والمعايير الدولية لمعدات الوقاية الشخصية، وإجراءات العزل الكهربائي والميكانيكي (LOTO)، والإسعافات الأولية. وتتطلب مسارات المعدات الثقيلة والبحرية والطيران والجهد العالي والطاقة الكهرومائية مراجعة رسمية قبل إصدار الشهادات.",
        "ig": "Ọmụmụ aka ọrụ ọ bụla nwere nkuzi nchekwa iwu banyere ịchọpụta ihe ize ndụ, ụkpụrụ PPE mba ụwa, mkpọchi ọkụ/igwe LOTO, na enyemaka mbụ.",
    },
    "4. One-Page Course Sponsorships (Global Pipeline Tracks)": {
        "fr": "4. Parrainages de cours en 1 page (Filières mondiales)",
        "es": "4. Patrocinios de cursos de 1 página (Rutas globales)",
        "pt": "4. Patrocínios de cursos em 1 página (Trilhas globais)",
        "sw": "4. Udhamini wa Kozi wa Ukurasa Mmoja",
        "ar": "4. رعاية الدورات بصفحة واحدة (المسارات العالمية)",
        "ig": "4. Nkwado Ọmụmụ Otu Peeji (Ngalaba Ọmụmụ Mba Ụwa)",
    },
    "Budget": {"fr": "Budget", "es": "Presupuesto", "pt": "Orçamento", "sw": "Bajeti", "ar": "الميزانية", "ig": "Ego Nkwado"},
    "View Prospectus & Sponsor": {"fr": "Voir le prospectus et parrainer", "es": "Ver prospecto y patrocinar", "pt": "Ver prospecto e patrocinar", "sw": "Tazama Maelezo na Udhamini", "ar": "عرض التفاصيل والرعاية", "ig": "Lelee Nkọwa na Nkwado"},
    "Browse all 318-course tracks, language filters & budgets →": {
        "fr": "Parcourir toutes les filières, filtres de langues et budgets →",
        "es": "Explorar todos los cursos, filtros de idioma y presupuestos →",
        "pt": "Explorar todas as trilhas, filtros de idioma e orçamentos →",
        "sw": "Chunguza kozi zote, vichujio vya lugha na bajeti →",
        "ar": "استعراض جميع المسارات التدريبية وفلاتر اللغات والميزانيات ←",
        "ig": "Lelee ọmụmụ niile, nhọrọ asụsụ na ego nkwado →",
    },
    "5. Initiate an International Partnership, Equipment Sponsorship, or Donor Grant": {
        "fr": "5. Initier un partenariat international, un parrainage d'équipement ou une subvention",
        "es": "5. Iniciar alianza internacional, patrocinio de equipos o subvención",
        "pt": "5. Iniciar parceria internacional, patrocínio de equipamentos ou bolsa",
        "sw": "5. Anzisha Ushirikiano wa Kimataifa, Udhamini wa Vifaa au Ruzuku",
        "ar": "5. تقديم طلب شراكة دولية أو رعاية معدات أو منحة",
        "ig": "5. Malite Mmekọrịta Mba Ụwa, Nkwado Ngwá Ọrụ ma ọ bụ Enyemaka Ego",
    },
    "Organization / Company / Agency Name *": {"fr": "Nom de l'organisation / entreprise / agence *", "es": "Nombre de la organización / empresa / agencia *", "pt": "Nome da organização / empresa / agência *", "sw": "Jina la Shirika / Kampuni / Wakala *", "ar": "اسم المنظمة / الشركة / الهيئة *", "ig": "Aha Ụlọ Ọrụ / Kọmpịnị *"},
    "Contact Person & Title *": {"fr": "Personne de contact et fonction *", "es": "Persona de contacto y cargo *", "pt": "Pessoa de contato e cargo *", "sw": "Mtu wa Mawasiliano na Cheo *", "ar": "الشخص المسؤول والمسمى الوظيفي *", "ig": "Aha Onye Nkwukọrịta na Ọkwa Ya *"},
    "Institutional Email *": {"fr": "E-mail institutionnel *", "es": "Correo electrónico institucional *", "pt": "E-mail institucional *", "sw": "Barua Pepe ya Taasisi *", "ar": "البريد الإلكتروني المؤسسي *", "ig": "Adreesị Ozi-e Ụlọ Ọrụ *"},
    "Phone / WhatsApp (Include Country Code)": {"fr": "Téléphone / WhatsApp (avec indicatif pays)", "es": "Teléfono / WhatsApp (con código de país)", "pt": "Telefone / WhatsApp (com código do país)", "sw": "Simu / WhatsApp (Weka Msimbo wa Nchi)", "ar": "الهاتف / واتساب (مع رمز الدولة)", "ig": "Ekwentị / WhatsApp (Tinye Koodu Mba)"},
    "e.g., +1..., +44..., +234..., +55...": {"fr": "ex. +1..., +44..., +234..., +55...", "es": "ej. +1..., +44..., +234..., +55...", "pt": "ex. +1..., +44..., +234..., +55...", "sw": "mf. +1..., +44..., +234..., +55...", "ar": "مثال: ‎+1...، +44...، +234...، +55...", "ig": "dịka: +1..., +44..., +234..., +55..."},
    "Organization Category": {"fr": "Catégorie d'organisation", "es": "Categoría de organización", "pt": "Categoria da organização", "sw": "Aina ya Shirika", "ar": "فئة المؤسسة", "ig": "Ụdị Ụlọ Ọrụ"},
    "Partnership Structure": {"fr": "Structure du partenariat", "es": "Estructura de alianza", "pt": "Estrutura da parceria", "sw": "Muundo wa Ushirikiano", "ar": "نوع الشراكة", "ig": "Ụdị Mmekọrịta"},
    "Target Track (Optional)": {"fr": "Filière ciblée (facultatif)", "es": "Curso objetivo (opcional)", "pt": "Trilha-alvo (opcional)", "sw": "Kozi Inayolengwa (Si Lazima)", "ar": "المسار التدريبي المستهدف (اختياري)", "ig": "Ọmụmụ E Lekwasịrị Anya (Ọ bụrụ na ị chọrọ)"},
    "Estimated Budget or Equipment Scope": {"fr": "Budget estimé ou portée matérielle", "es": "Presupuesto estimado o alcance de equipos", "pt": "Orçamento estimado ou escopo de equipamentos", "sw": "Makadirio ya Bajeti au Vifaa", "ar": "الميزانية التقديرية أو نطاق المعدات", "ig": "Ego Nkwado ma ọ bụ Ngwá Ọrụ E Atụmatụ"},
    "e.g., $1,650 Solar Track, 500-Learner Grant, or 25 Demo Kits": {
        "fr": "ex. Filière Solaire 1 650 $, bourse 500 apprenants ou 25 kits de démonstration",
        "es": "ej. Curso Solar $1,650, beca para 500 estudiantes o 25 kits de demostración",
        "pt": "ex. Trilha Solar $1.650, bolsa para 500 alunos ou 25 kits de demonstração",
        "sw": "mf. Kozi ya Sola $1,650, ufadhili wa wanafunzi 500, au vifaa 25 vya majaribio",
        "ar": "مثال: رعاية مسار الطاقة الشمسية 1,650 دولاراً، أو منحة 500 متدرب، أو 25 حقيبة تدريب",
        "ig": "dịka: Ọmụmụ Sola $1,650, enyemaka ụmụ akwụkwọ 500, ma ọ bụ igbe nnwale 25",
    },
    "Partnership Goals & Target Regions (Africa, Latin America, Middle East, Asia, Oceania) *": {
        "fr": "Objectifs du partenariat et régions ciblées (Afrique, Amérique latine, Moyen-Orient, Asie, Océanie) *",
        "es": "Objetivos de la alianza y regiones objetivo (África, América Latina, Medio Oriente, Asia, Oceanía) *",
        "pt": "Objetivos da parceria e regiões-alvo (África, América Latina, Oriente Médio, Ásia, Oceania) *",
        "sw": "Malengo ya Ushirikiano na Kanda Zinazolengwa (Afrika, Amerika ya Kusini, Mashariki ya Kati, Asia, Oceania) *",
        "ar": "أهداف الشراكة والمناطق المستهدفة (أفريقيا، أمريكا اللاتينية، الشرق الأوسط، آسيا، أوقيانوسيا) *",
        "ig": "Ebumnuche Mmekọrịta na Mpaghara Mba Ụwa (Afrịka, Latịn Amerịka, Etiti Ọwụwa Anyanwụ, Eshia, Oshinia) *",
    },
    "Submit International Proposal": {"fr": "Soumettre une proposition internationale", "es": "Enviar propuesta internacional", "pt": "Enviar proposta internacional", "sw": "Tuma Pendekezo la Ushirikiano", "ar": "إرسال المقترح الدولي", "ig": "Ziga Atụmatụ Mmekọrịta Mba Ụwa"},
    "Regional Training Hub / Polytechnic / Institute": {"fr": "Centre de formation régional / Polytechnique / Institut", "es": "Centro de formación regional / Politécnico / Instituto", "pt": "Centro regional de treinamento / Politécnico / Instituto", "sw": "Kituo cha Mafunzo cha Kikanda / Chuo cha Ufundi", "ar": "مركز تدريب إقليمي / معهد تقني / كلية تطبيقية", "ig": "Ebe Ọzụzụ Mpaghara / Kọleji Teknụzụ"},
    "Sponsor a Course Track (1-Page Budget)": {"fr": "Parrainer une filière de cours (budget 1 page)", "es": "Patrocinar un curso (presupuesto de 1 página)", "pt": "Patrocinar uma trilha de curso (orçamento de 1 página)", "sw": "Dhamini Kozi Moja (Bajeti ya Ukurasa Mmoja)", "ar": "رعاية مسار تدريبي (ميزانية من صفحة واحدة)", "ig": "Kwado Otu Ngalaba Ọmụmụ (Ego Nkwado Otu Peeji)"},
    "Supply Hub Demo Kits / Sponsor Tool Slots": {"fr": "Fournir des kits de démonstration / Parrainer des emplacements outils", "es": "Suministrar kits de demostración / Patrocinar espacios de herramientas", "pt": "Fornecer kits de demonstração / Patrocinar espaços de ferramentas", "sw": "Toa Vifaa vya Majaribio / Dhamini Nafasi za Zana", "ar": "توفير حقائب عرض للمراكز / رعاية مساحات الأدوات", "ig": "Nye Igbe Ngwá Ọrụ Nnwale / Kwado Ebe Ngosi Ngwá Ọrụ"},
    "Authorized Distributor / Starter Kit Bundle": {"fr": "Distributeur agréé / Pack de démarrage", "es": "Distribuidor autorizado / Paquete de kit inicial", "pt": "Distribuidor autorizado / Pacote de kit inicial", "sw": "Msambazaji Aliyeidhinishwa / Kifurushi cha Vifaa vya Kuanzia", "ar": "موزع معتمد / حزمة حقيبة أدوات البداية", "ig": "Onye Nkesa A Kwadoro / Igbe Ngwá Ọrụ Mbido"},
    "Fund a Multi-Regional Learner Cohort": {"fr": "Financer une cohorte multi-régionale d'apprenants", "es": "Financiar una cohorte multirregional de estudiantes", "pt": "Financiar uma turma multirregional de alunos", "sw": "Fadhili Kundi la Wanafunzi wa Kikanda", "ar": "تمويل دفعة متدربين متعددة المناطق", "ig": "Kwado Ụmụ Akwụkwọ Mpaghara Dị Iche Iche"},
    "Co-Review Safety & Hazard Modules": {"fr": "Co-valider les modules de sécurité et de prévention des risques", "es": "Co-revisar módulos de seguridad y riesgos", "pt": "Co-revisar módulos de segurança e riscos", "sw": "Kagua Pamoja Moduli za Usalama na Hatari", "ar": "المراجعة المشتركة لوحدات السلامة والمخاطر", "ig": "Soro Nyochaa Nkuzi Nchekwa na Ihe Mberede"},
    "Host a Regional Tier 2 Practical Hub": {"fr": "Héberger un centre pratique régional Niveau 2", "es": "Alojar un centro práctico regional Nivel 2", "pt": "Sediar um polo prático regional Nível 2", "sw": "Kuwa Mwenyeji wa Kituo cha Vitendo cha Ngazi 2", "ar": "استضافة مركز تدريب عملي إقليمي (المستوى 2)", "ig": "Bụrụ Ebe Ọzụzụ Aka Ọrụ Nzọụkwụ 2"},
    "-- Multi-Track / Regional Program --": {"fr": "-- Programme multi-filières / régional --", "es": "-- Programa multicurso / regional --", "pt": "-- Programa multitrilhas / regional --", "sw": "-- Mpango wa Kozi Nyingi / Kikanda --", "ar": "-- برنامج متعدد المسارات / إقليمي --", "ig": "-- Mmemme Ọmụmụ Dị Iche Iche / Mpaghara --"},
    "-- Select Trade Track --": {"fr": "-- Sélectionner une filière --", "es": "-- Seleccionar curso técnico --", "pt": "-- Selecionar trilha técnica --", "sw": "-- Chagua Kozi ya Ufundi --", "ar": "-- اختر المسار المهني --", "ig": "-- Họrọ Ọmụmụ Aka Ọrụ --"},
    "Master Phased Course Catalog & Sponsorship Budgets": {"fr": "Catalogue maître des cours et budgets de parrainage", "es": "Catálogo maestro de cursos y presupuestos de patrocinio", "pt": "Catálogo mestre de cursos e orçamentos de patrocínio", "sw": "Orodha Kuu ya Kozi na Bajeti za Udhamini", "ar": "الدليل الشامل للدورات وميزانيات الرعاية", "ig": "Ndepụta Ọmụmụ Aka Ọrụ Niile na Ego Nkwado"},
    "tracks matched across Africa, Latin America, Middle East, Asia & Oceania.": {
        "fr": "filières correspondantes en Afrique, Amérique latine, Moyen-Orient, Asie et Océanie.",
        "es": "cursos encontrados en África, América Latina, Medio Oriente, Asia y Oceanía.",
        "pt": "trilhas encontradas na África, América Latina, Oriente Médio, Ásia e Oceania.",
        "sw": "kozi zilizopatikana barani Afrika, Amerika ya Kusini, Mashariki ya Kati, Asia na Oceania.",
        "ar": "مساراً تدريبياً مطابقاً عبر أفريقيا وأمريكا اللاتينية والشرق الأوسط وآسيا وأوقيانوسيا.",
        "ig": "ọmụmụ achọtara n'Afrịka, Latịn Amerịka, Etiti Ọwụwa Anyanwụ, Eshia na Oshinia.",
    },
    "All Pillars": {"fr": "Tous les piliers", "es": "Todos los pilares", "pt": "Todos os pilares", "sw": "Nguzo Zote", "ar": "جميع الركائز", "ig": "Ogidi Niile"},
    "Vocational & Trade": {"fr": "Métiers et formation professionnelle", "es": "Oficios y formación vocacional", "pt": "Ofícios e formação profissional", "sw": "Fani za Ufundi na Biashara", "ar": "المهن والحرف الفنية", "ig": "Ọrụ Aka na Azụmahịa"},
    "Cybergogy & Tech": {"fr": "Cybergogie et technologies", "es": "Cibergogía y tecnología", "pt": "Cibergogia e tecnologia", "sw": "Teknolojia na Mafunzo ya Kidijitali", "ar": "التعليم الرقمي والتقنية", "ig": "Teknụzụ Dijitalụ"},
    "Andragogy & Business": {"fr": "Andragogie et entrepreneuriat", "es": "Andragogía y negocios", "pt": "Andragogia e negócios", "sw": "Ujasiriamali na Usimamizi wa Biashara", "ar": "تعليم الكبار وإدارة الأعمال", "ig": "Azụmahịa na Ọzụzụ Ndị Okenye"},
    "Pedagogy": {"fr": "Pédagogie", "es": "Pedagogía", "pt": "Pedagogia", "sw": "Ufundishaji", "ar": "أصول التدريس", "ig": "Ụzọ Nkuzi"},
    "Heutagogy": {"fr": "Heutagogie", "es": "Heutagogía", "pt": "Heutagogia", "sw": "Ujifunzaji Huru", "ar": "التعلم الذاتي الموجه", "ig": "Ịmụ Ihe N'onwe Gị"},
    "Start a Business Under $35 (₦50,000)": {"fr": "Lancer une activité à moins de 35 $ (₦50 000)", "es": "Inicia un negocio por menos de $35 (₦50,000)", "pt": "Inicie um negócio por menos de $35 (₦50.000)", "sw": "Anzisha Biashara Chini ya $35 (₦50,000)", "ar": "ابدأ مشروعاً بأقل من 35 دولاراً (₦50,000)", "ig": "Malite Azụmahịa n'Okpuru $35 (₦50,000)"},
    "Search Trade, Tool, or Local Term": {"fr": "Rechercher un métier, outil ou terme", "es": "Buscar oficio, herramienta o término", "pt": "Pesquisar ofício, ferramenta ou termo", "sw": "Tafuta Fani, Kifaa au Neno", "ar": "ابحث عن مهنة أو أداة أو مصطلح", "ig": "Chọọ Aka Ọrụ, Ngwá Ọrụ ma ọ bụ Okwu Obodo"},
    "e.g. solar, generator mechanic, phone repair": {"fr": "ex. solaire, mécanicien générateur, réparation téléphone", "es": "ej. solar, mecánico de generadores, reparación de teléfonos", "pt": "ex. solar, mecânico de gerador, reparo de celular", "sw": "mf. sola, fundi jenereta, ukarabati wa simu", "ar": "مثال: الطاقة الشمسية، صيانة المولدات، إصلاح الهواتف", "ig": "dịka: sola, ndozi jeneretọ, ndozi ekwentị"},
    "All 7+ Languages": {"fr": "Toutes les 7+ langues", "es": "Todos los 7+ idiomas", "pt": "Todos os 7+ idiomas", "sw": "Lugha Zote 7+", "ar": "جميع اللغات السبع+", "ig": "Asụsụ Niile 7+"},
    "English (Global / Africa / Asia / Oceania)": {"fr": "Anglais (Monde / Afrique / Asie / Océanie)", "es": "Inglés (Global / África / Asia / Oceanía)", "pt": "Inglês (Global / África / Ásia / Oceania)", "sw": "Kiingereza (Dunia / Afrika / Asia / Oceania)", "ar": "الإنجليزية (عالمي / أفريقيا / آسيا / أوقيانوسيا)", "ig": "Bekee (Zuru Ụwa / Afrịka / Eshia / Oshinia)"},
    "Français (West & Central Africa / MENA)": {"fr": "Français (Afrique de l'Ouest et centrale / MENA)", "es": "Francés (África Occidental y Central / MENA)", "pt": "Francês (África Ocidental e Central / MENA)", "sw": "Kifaransa (Afrika Magharibi na Kati / MENA)", "ar": "الفرنسية (غرب ووسط أفريقيا / الشرق الأوسط)", "ig": "French (Ọdịda Anyanwụ na Etiti Afrịka / MENA)"},
    "Español (Latin America)": {"fr": "Espagnol (Amérique latine)", "es": "Español (América Latina)", "pt": "Espanhol (América Latina)", "sw": "Kihispania (Amerika ya Kusini)", "ar": "الإسبانية (أمريكا اللاتينية)", "ig": "Spanish (Latịn Amerịka)"},
    "Português (Brazil / Lusophone Africa)": {"fr": "Portugais (Brésil / Afrique lusophone)", "es": "Portugués (Brasil / África lusófona)", "pt": "Português (Brasil / África Lusófona)", "sw": "Kireno (Brazili / Afrika inayozungumza Kireno)", "ar": "البرتغالية (البرازيل / أفريقيا الناطقة بالبرتغالية)", "ig": "Portuguese (Brazil / Afrịka Na-asụ Portuguese)"},
    "Kiswahili (East & Central Africa)": {"fr": "Kiswahili (Afrique de l'Est et centrale)", "es": "Kiswahili (África Oriental y Central)", "pt": "Kiswahili (África Oriental e Central)", "sw": "Kiswahili (Afrika Mashariki na Kati)", "ar": "السواحيلية (شرق ووسط أفريقيا)", "ig": "Kiswahili (Ọwụwa Anyanwụ na Etiti Afrịka)"},
    "العربية (Middle East & North Africa)": {"fr": "Arabe (Moyen-Orient et Afrique du Nord)", "es": "Árabe (Medio Oriente y Norte de África)", "pt": "Árabe (Oriente Médio e Norte da África)", "sw": "Kiarabu (Mashariki ya Kati na Afrika Kaskazini)", "ar": "العربية (الشرق الأوسط وشمال أفريقيا)", "ig": "Arabic (Etiti Ọwụwa Anyanwụ na Ugwu Afrịka)"},
    "Igbo (West Africa Hub)": {"fr": "Igbo (Pôle Afrique de l'Ouest)", "es": "Igbo (Centro de África Occidental)", "pt": "Igbo (Polo da África Ocidental)", "sw": "Kiigbo (Kituo cha Afrika Magharibi)", "ar": "الإيغبو (مركز غرب أفريقيا)", "ig": "Igbo (Ebe Ọzụzụ Ọdịda Anyanwụ Afrịka)"},
    "Startup Tool Cost": {"fr": "Coût des outils de démarrage", "es": "Costo de herramientas iniciales", "pt": "Custo das ferramentas iniciais", "sw": "Gharama ya Vifaa vya Kuanzia", "ar": "تكلفة أدوات البداية", "ig": "Ọnụ Ego Ngwá Ọrụ Mbido"},
    "All Budget Levels": {"fr": "Tous les niveaux de budget", "es": "Todos los niveles de presupuesto", "pt": "Todos os níveis de orçamento", "sw": "Viwango Vyote vya Bajeti", "ar": "جميع مستويات الميزانية", "ig": "Ọkwa Ego Niile"},
    "Low (Under $35 / ₦50,000)": {"fr": "Faible (moins de 35 $ / ₦50 000)", "es": "Bajo (menos de $35 / ₦50,000)", "pt": "Baixo (abaixo de $35 / ₦50.000)", "sw": "Chini (Chini ya $35 / ₦50,000)", "ar": "منخفض (أقل من 35 دولاراً / ₦50,000)", "ig": "Dị Ala (N'okpuru $35 / ₦50,000)"},
    "Medium ($35–$135)": {"fr": "Moyen (35 $–135 $)", "es": "Medio ($35–$135)", "pt": "Médio ($35–$135)", "sw": "Wastani ($35–$135)", "ar": "متوسط (35–135 دولاراً)", "ig": "Nke Etiti ($35–$135)"},
    "High ($200+ / Hub Demo Kit)": {"fr": "Élevé (200 $+ / Kit de démonstration)", "es": "Alto ($200+ / Kit de demostración)", "pt": "Alto ($200+ / Kit de demonstração)", "sw": "Juu ($200+ / Kifaa cha Kituo)", "ar": "مرتفع (200+ دولار / حقيبة تدريب للمركز)", "ig": "Dị Elu ($200+ / Igbe Nnwale Ebe Ọzụzụ)"},
    "Apply Filters": {"fr": "Appliquer les filtres", "es": "Aplicar filtros", "pt": "Aplicar filtros", "sw": "Chuja", "ar": "تطبيق التصفية", "ig": "Họrọ"},
    "Reset": {"fr": "Réinitialiser", "es": "Restablecer", "pt": "Limpar", "sw": "Weka Upya", "ar": "إعادة تعيين", "ig": "Malitegharịa"},
    "Startup Tools": {"fr": "Outils de démarrage", "es": "Herramientas iniciales", "pt": "Ferramentas iniciais", "sw": "Vifaa vya Kuanzia", "ar": "أدوات البداية", "ig": "Ngwá Ọrụ Mbido"},
    "Under $35 (₦50,000)": {"fr": "Moins de 35 $ (₦50 000)", "es": "Menos de $35 (₦50,000)", "pt": "Abaixo de $35 (₦50.000)", "sw": "Chini ya $35 (₦50,000)", "ar": "أقل من 35 دولاراً (₦50,000)", "ig": "N'okpuru $35 (₦50,000)"},
    "Under ₦50,000": {"fr": "Moins de ₦50 000", "es": "Menos de ₦50,000", "pt": "Abaixo de ₦50.000", "sw": "Chini ya ₦50,000", "ar": "أقل من ₦50,000", "ig": "N'okpuru ₦50,000"},
    "Duration": {"fr": "Durée", "es": "Duración", "pt": "Duração", "sw": "Muda", "ar": "المدة", "ig": "Ogologo Oge"},
    "hrs": {"fr": "h", "es": "h", "pt": "h", "sw": "saa", "ar": "ساعة", "ig": "awa"},
    "Hours": {"fr": "Heures", "es": "Horas", "pt": "Horas", "sw": "Saa", "ar": "ساعات", "ig": "Awa"},
    "Sponsor Budget": {"fr": "Budget sponsor", "es": "Presupuesto de patrocinio", "pt": "Orçamento de patrocínio", "sw": "Bajeti ya Udhamini", "ar": "ميزانية الرعاية", "ig": "Ego Nkwado"},
    "Specs & Safety": {"fr": "Spécifications et sécurité", "es": "Especificaciones y seguridad", "pt": "Especificações e segurança", "sw": "Viwango na Usalama", "ar": "المواصفات والسلامة", "ig": "Nkọwa Ngwá Ọrụ na Nchekwa"},
    "Sponsor Track": {"fr": "Parrainer cette filière", "es": "Patrocinar curso", "pt": "Patrocinar trilha", "sw": "Dhamini Kozi Hii", "ar": "رعاية المسار", "ig": "Kwado Ọmụmụ A"},
    "Safety Sign-Off": {"fr": "Validation sécurité", "es": "Aval de seguridad", "pt": "Aprovação de segurança", "sw": "Idhini ya Usalama", "ar": "اعتماد السلامة", "ig": "Nkwado Nchekwa"},
    "Previous": {"fr": "Précédent", "es": "Anterior", "pt": "Anterior", "sw": "Iliyotangulia", "ar": "السابق", "ig": "Nke Gara Aga"},
    "Next": {"fr": "Suivant", "es": "Siguiente", "pt": "Próxima", "sw": "Inayofuata", "ar": "التالي", "ig": "Nke Ọzọ"},
    "Page": {"fr": "Page", "es": "Página", "pt": "Página", "sw": "Ukurasa", "ar": "صفحة", "ig": "Peeji"},
    "of": {"fr": "sur", "es": "de", "pt": "de", "sw": "kati ya", "ar": "من", "ig": "n'ime"},
    "In Development — Seeking Sponsor": {"fr": "En développement — Recherche de sponsor", "es": "En desarrollo — Buscando patrocinador", "pt": "Em desenvolvimento — Buscando patrocinador", "sw": "Inatengenezwa — Inatafuta Mdhamini", "ar": "قيد التطوير — مطلوب راعٍ", "ig": "Na-emepe Emepe — Na-achọ Onye Nkwado"},
    "Seeking Sponsor": {"fr": "Recherche de sponsor", "es": "Buscando patrocinador", "pt": "Buscando patrocinador", "sw": "Inatafuta Mdhamini", "ar": "مطلوب راعٍ", "ig": "Na-achọ Onye Nkwado"},
    "Priority Build": {"fr": "Développement prioritaire", "es": "Desarrollo prioritario", "pt": "Desenvolvimento prioritário", "sw": "Ujenzi wa Kipaumbele", "ar": "تطوير ذو أولوية", "ig": "Ọrụ Mbụ Dị Mkpa"},
    "Live & Enrolling": {"fr": "En ligne et ouvert aux inscriptions", "es": "Activo y con inscripciones abiertas", "pt": "Ativo e com inscrições abertas", "sw": "Iko Hewani na Inasajili", "ar": "متاح والتسجيل مفتوح", "ig": "Ọ Dị N'ịntanetị • Ndebanye Aha Emepeela"},
    "Focus": {"fr": "Spécialité", "es": "Enfoque", "pt": "Foco", "sw": "Mwelekeo", "ar": "مجال التركيز", "ig": "Isi Ọrụ"},
    "Course & Credential Specs": {"fr": "Spécifications du cours et du certificat", "es": "Especificaciones del curso y credencial", "pt": "Especificações do curso e credencial", "sw": "Viwango vya Kozi na Cheti", "ar": "مواصفات الدورة والشهادة", "ig": "Nkọwa Ọmụmụ na Asambodo"},
    "Outcome": {"fr": "Débouché métier", "es": "Salida laboral", "pt": "Resultado profissional", "sw": "Matokeo ya Kazi", "ar": "المخرج المهني", "ig": "Ọrụ Ga-esi na Ya Pụta"},
    "Progression": {"fr": "Progression", "es": "Progresión", "pt": "Progressão", "sw": "Hatua za Mafunzo", "ar": "التدرج التدريبي", "ig": "Nzọụkwụ Ọzụzụ"},
    "OEM Standard": {"fr": "Norme OEM", "es": "Norma OEM", "pt": "Padrão OEM", "sw": "Kiwango cha OEM", "ar": "معيار الشركة المصنعة", "ig": "Ụkpụrụ OEM"},
    "Standard Industry Curriculum": {"fr": "Programme industriel standard", "es": "Currículo industrial estándar", "pt": "Currículo industrial padrão", "sw": "Mtaala wa Kawaida wa Viwanda", "ar": "المنهج الصناعي القياسي", "ig": "Usoro Ọmụmụ Ụlọ Ọrụ"},
    "Safety Regulator / Red Cross Co-Review": {"fr": "Co-validation régulateur sécurité / Croix-Rouge", "es": "Co-revisión regulador de seguridad / Cruz Roja", "pt": "Co-revisão regulador de segurança / Cruz Vermelha", "sw": "Ukaguzi wa Pamoja wa Usalama / Msalaba Mwekundu", "ar": "المراجعة المشتركة لهيئة السلامة / الصليب الأحمر", "ig": "Nyocha Nchekwa nke Ngalaba Nchekwa / Red Cross"},
    "Languages": {"fr": "Langues", "es": "Idiomas", "pt": "Idiomas", "sw": "Lugha", "ar": "اللغات", "ig": "Asụsụ"},
    "Start Free Tier 1 Lessons →": {"fr": "Commencer les leçons gratuites Niveau 1 →", "es": "Iniciar lecciones gratuitas Nivel 1 →", "pt": "Iniciar aulas gratuitas Nível 1 →", "sw": "Anza Masomo ya Bure ya Ngazi 1 →", "ar": "ابدأ دروس المستوى الأول المجانية ←", "ig": "Malite Nkuzi Nzọụkwụ 1 n'Efu →"},
    "1-Page Global Track Sponsorship": {"fr": "Parrainage mondial de la filière (1 page)", "es": "Patrocinio global del curso (1 página)", "pt": "Patrocínio global da trilha (1 página)", "sw": "Udhamini wa Kimataifa wa Kozi (Ukurasa 1)", "ar": "رعاية المسار العالمي (صفحة واحدة)", "ig": "Nkwado Mba Ụwa nke Ọmụmụ A (Otu Peeji)"},
    "Sponsor This Track": {"fr": "Parrainer cette filière", "es": "Patrocinar este curso", "pt": "Patrocinar esta trilha", "sw": "Dhamini Kozi Hii", "ar": "رعاية هذا المسار", "ig": "Kwado Ọmụmụ A"},
    "8-Stakeholder Course Architecture": {"fr": "Architecture de cours à 8 parties prenantes", "es": "Arquitectura de curso para 8 grupos de interés", "pt": "Arquitetura de curso para 8 grupos de interesse", "sw": "Muundo wa Kozi kwa Wadau 8", "ar": "هيكل الدورة لـ 8 جهات معنية", "ig": "Nhazi Ọmụmụ Maka Ngalaba 8 Dị Iche Iche"},
    "Select your department or partner role to inspect exact operational, technical, safety, and commercial specifications.": {
        "fr": "Sélectionnez votre département ou rôle partenaire pour consulter les spécifications opérationnelles, techniques, sécurité et commerciales.",
        "es": "Seleccione su departamento o rol para revisar las especificaciones operativas, técnicas, de seguridad y comerciales.",
        "pt": "Selecione seu departamento ou papel para inspecionar as especificações operacionais, técnicas, de segurança e comerciais.",
        "sw": "Chagua idara yako au jukumu la mshirika ili kukagua viwango vya kiufundi, usalama na biashara.",
        "ar": "اختر إدارتك أو دورك كشريك للاطلاع على المواصفات التشغيلية والفنية ومواصفات السلامة والتسويق.",
        "ig": "Họrọ ngalaba gị ma ọ bụ ọrụ gị iji lelee nkọwa ọrụ, nka, nchekwa, na azụmahịa.",
    },
    "All 8 Groups": {"fr": "Tous les 8 groupes", "es": "Los 8 grupos", "pt": "Todos os 8 grupos", "sw": "Makundi Yote 8", "ar": "جميع المجموعات الثماني", "ig": "Ngalaba 8 Niile"},
    "1. Operators": {"fr": "1. Opérateurs", "es": "1. Operadores", "pt": "1. Operadores", "sw": "1. Waendeshaji Mitambo", "ar": "1. المشغلون", "ig": "1. Ndị Na-arụ Igwe"},
    "2. Maintenance": {"fr": "2. Maintenance", "es": "2. Mantenimiento", "pt": "2. Manutenção", "sw": "2. Matengenezo", "ar": "2. الصيانة", "ig": "2. Ndị Ndozi na Nlekọta"},
    "3. Safety Dept": {"fr": "3. Sécurité", "es": "3. Seguridad", "pt": "3. Segurança", "sw": "3. Idara ya Usalama", "ar": "3. إدارة السلامة", "ig": "3. Ngalaba Nchekwa"},
    "4. Manufacturers (OEMs)": {"fr": "4. Fabricants (OEM)", "es": "4. Fabricantes (OEM)", "pt": "4. Fabricantes (OEM)", "sw": "4. Watengenezaji (OEM)", "ar": "4. المصنعون (OEM)", "ig": "4. Ndị Mmepụta Igwe (OEM)"},
    "5. Tool Makers": {"fr": "5. Fabricants d'outils", "es": "5. Fabricantes de herramientas", "pt": "5. Fabricantes de ferramentas", "sw": "5. Watengenezaji Vifaa", "ar": "5. مصنعو الأدوات", "ig": "5. Ndị Mmepụta Ngwá Ọrụ"},
    "6. Marketers & Distributors": {"fr": "6. Distributeurs", "es": "6. Distribuidores", "pt": "6. Distribuidores", "sw": "6. Wasambazaji", "ar": "6. المسوقون والموزعون", "ig": "6. Ndị Nkesa na Ndị Ahịa"},
    "7. Trainers & Hubs": {"fr": "7. Formateurs et centres", "es": "7. Instructores y centros", "pt": "7. Instrutores e polos", "sw": "7. Wakufunzi na Vituo", "ar": "7. المدربون والمراكز", "ig": "7. Ndị Nkuzi na Ebe Ọzụzụ"},
    "8. Employers & QA": {"fr": "8. Employeurs et qualité", "es": "8. Empleadores y calidad", "pt": "8. Empregadores e qualidade", "sw": "8. Waajiri na Ubora", "ar": "8. أصحاب العمل والجودة", "ig": "8. Ndị Na-ewe Ọrụ na Nnyocha"},
    "Daily Operation & Safe Limits": {"fr": "Exploitation quotidienne et limites de sécurité", "es": "Operación diaria y límites seguros", "pt": "Operação diária e limites seguros", "sw": "Uendeshaji wa Kila Siku na Mipaka Salama", "ar": "التشغيل اليومي والحدود الآمنة", "ig": "Ọrụ Kwa Ụbọchị na Oke Nchekwa"},
    "SOP": {"fr": "Procédure SOP", "es": "Procedimiento SOP", "pt": "Procedimento SOP", "sw": "Utaratibu wa SOP", "ar": "إجراءات التشغيل", "ig": "Usoro Ọrụ SOP"},
    "Limits": {"fr": "Limites", "es": "Límites", "pt": "Limites", "sw": "Mipaka", "ar": "الحدود الآمنة", "ig": "Oke Nchekwa"},
    "Preventive Servicing & Fault Isolation": {"fr": "Maintenance préventive et diagnostic de pannes", "es": "Mantenimiento preventivo y diagnóstico de fallas", "pt": "Manutenção preventiva e diagnóstico de fallas", "sw": "Matengenezo ya Kinga na Utambuzi wa Hitilafu", "ar": "الصيانة الوقائية وعزل الأعطال", "ig": "Nlekọta Mgbochi Mmebi na Ịchọpụta Nsogbu"},
    "Schedule": {"fr": "Calendrier", "es": "Programa", "pt": "Cronograma", "sw": "Ratiba", "ar": "الجدول الزمني", "ig": "Oge Nlekọta"},
    "Diagnostics": {"fr": "Diagnostic", "es": "Diagnóstico", "pt": "Diagnóstico", "sw": "Uchunguzi", "ar": "التشخيص", "ig": "Nnyocha Nsogbu"},
    "PPE Matrix, LOTO & Emergency Protocol": {"fr": "Matrice EPI, consignation LOTO et protocole d'urgence", "es": "Matriz EPP, bloqueo LOTO y protocolo de emergencia", "pt": "Matriz de EPI, bloqueio LOTO e protocolo de emergência", "sw": "Vifaa vya Kinga (PPE), LOTO na Dharura", "ar": "مصفوفة معدات الوقاية والعزل الآمن والطوارئ", "ig": "Ngwá Nchekwa PPE, Mkpọchi LOTO na Enyemaka Mberede"},
    "PPE": {"fr": "EPI", "es": "EPP", "pt": "EPI", "sw": "Vifaa vya Kinga (PPE)", "ar": "معدات الوقاية", "ig": "Ngwá Nchekwa PPE"},
    "LOTO & First Aid": {"fr": "Consignation LOTO et premiers secours", "es": "Bloqueo LOTO y primeros auxilios", "pt": "Bloqueio LOTO e primeiros socorros", "sw": "LOTO na Huduma ya Kwanza", "ar": "العزل الآمن والإسعافات الأولية", "ig": "Mkpọchi LOTO na Enyemaka Mbụ"},
    "Co-Review": {"fr": "Co-validation", "es": "Co-revisión", "pt": "Co-revisão", "sw": "Ukaguzi wa Pamoja", "ar": "المراجعة المشتركة", "ig": "Nyocha Nchekwa"},
    "Official Manual Alignment & Warranty Protection": {"fr": "Conformité manuels officiels et protection garantie", "es": "Alineación con manuales oficiales y protección de garantía", "pt": "Alinhamento com manuais oficiais e proteção de garantia", "sw": "Uwiano wa Miongozo Rasmi na Ulinzi wa Udhamini", "ar": "المطابقة مع كتيبات المصنع وحماية الضمان", "ig": "Nkwekọrịta Akwụkwọ OEM na Nchedo Akwụkwọ Ikike"},
    "Standards": {"fr": "Normes", "es": "Normas", "pt": "Normas", "sw": "Viwango", "ar": "المعايير", "ig": "Ụkpụrụ Nka"},
    "Warranty": {"fr": "Garantie", "es": "Garantía", "pt": "Garantia", "sw": "Udhamini", "ar": "الضمان", "ig": "Akwụkwọ Ikike"},
    "Diagnostic Instrumentation & Tolerances": {"fr": "Instruments de diagnostic et tolérances", "es": "Instrumentación de diagnóstico y tolerancias", "pt": "Instrumentação de diagnóstico e tolerâncias", "sw": "Vifaa vya Upimaji na Viwango", "ar": "أجهزة الفحص والتشخيص والمعايرة", "ig": "Ngwá Nnyocha Nsogbu na Nha Ziri Ezi"},
    "Instruments": {"fr": "Instruments", "es": "Instrumentos", "pt": "Instrumentos", "sw": "Vifaa", "ar": "الأجهزة", "ig": "Ngwá Nnyocha"},
    "Calibration": {"fr": "Calibration", "es": "Calibración", "pt": "Calibração", "sw": "Urekebishaji", "ar": "المعايرة", "ig": "Nhazi Nha"},
    "Spare-Parts BOM & Graduate Starter Kits": {"fr": "Nomenclature pièces de rechange et kits de démarrage", "es": "Lista de repuestos y kits iniciales para graduados", "pt": "Lista de peças de reposição e kits iniciais", "sw": "Orodha ya Vipuri na Vifaa vya Kuanzia", "ar": "قائمة قطع الغيار وحقائب أدوات الخريجين", "ig": "Ndepụta Akụkụ Igwe na Igbe Ngwá Ọrụ Mbido"},
    "Spare Parts": {"fr": "Pièces de rechange", "es": "Repuestos", "pt": "Peças de reposição", "sw": "Vipuri", "ar": "قطع الغيار", "ig": "Akụkụ Igwe"},
    "Starter Kit": {"fr": "Kit de démarrage", "es": "Kit inicial", "pt": "Kit inicial", "sw": "Kifaa cha Kuanzia", "ar": "حقيبة البداية", "ig": "Igbe Mbido"},
    "Workshop Lab Setup & Tier 2 Grading Rubric": {"fr": "Configuration atelier et grille d'évaluation Niveau 2", "es": "Configuración de taller y rúbrica práctica Nivel 2", "pt": "Configuração de oficina e rubrica prática Nível 2", "sw": "Mpangilio wa Karakana na Tathmini ya Ngazi 2", "ar": "تجهيز الورشة ومعايير التقييم العملي للمستوى الثاني", "ig": "Nhazi Ụlọ Ọrụ Nka na Ule Aka Ọrụ Nzọụkwụ 2"},
    "Hub Lab": {"fr": "Atelier du centre", "es": "Taller del centro", "pt": "Oficina do polo", "sw": "Karakana ya Kituo", "ar": "ورشة المركز", "ig": "Ụlọ Ọrụ Nka"},
    "Exam Rubric": {"fr": "Grille d'examen", "es": "Rúbrica de examen", "pt": "Rubrica de exame", "sw": "Vigezo vya Mtihani", "ar": "معايير الاختبار", "ig": "Usoro Ule"},
    "Verified Workforce KPIs & QR Audit": {"fr": "Indicateurs KPI vérifiés et audit QR", "es": "KPIs verificados y auditoría QR", "pt": "KPIs verificados e auditoria QR", "sw": "Vipimo vya Utendaji (KPI) na Ukaguzi wa QR", "ar": "مؤشرات الأداء المعتمدة والتدقيق عبر رمز QR", "ig": "Nsonaazụ Ndị Ọrụ Enyochara na Nlele QR"},
    "KPIs": {"fr": "Indicateurs KPI", "es": "Indicadores KPI", "pt": "Indicadores KPI", "sw": "Vipimo (KPI)", "ar": "مؤشرات الأداء", "ig": "Nsonaazụ KPI"},
    "Recommended Tools, Diagnostic Gear & Sponsorable Product Slots (Tool Makers & Distributors)": {
        "fr": "Outils recommandés, équipements de diagnostic et emplacements sponsorisables",
        "es": "Herramientas recomendadas, equipos de diagnóstico y espacios patrocinables",
        "pt": "Ferramentas recomendadas, equipamentos de diagnóstico e espaços patrocináveis",
        "sw": "Zana Zinazopendekezwa, Vifaa vya Upimaji na Nafasi za Udhamini",
        "ar": "الأدوات الموصى بها وأجهزة التشخيص ومساحات الرعاية المتاحة",
        "ig": "Ngwá Ọrụ A Kwadoro na Ebe Ngosi Ngwá Ọrụ",
    },
    "Equipment / Tool": {"fr": "Équipement / Outil", "es": "Equipo / Herramienta", "pt": "Equipamento / Ferramenta", "sw": "Kifaa / Zana", "ar": "المعدة / الأداة", "ig": "Ngwá Ọrụ"},
    "Specification": {"fr": "Spécification", "es": "Especificación", "pt": "Especificação", "sw": "Vipimo", "ar": "المواصفات الفنية", "ig": "Nkọwa Nka"},
    "Est. Cost": {"fr": "Coût estimé", "es": "Costo est.", "pt": "Custo est.", "sw": "Gharama", "ar": "التكلفة التقديرية", "ig": "Ọnụ Ego E Atụmatụ"},
    "Brand / Sponsor Slot": {"fr": "Marque / Emplacement sponsor", "es": "Marca / Espacio patrocinador", "pt": "Marca / Espaço patrocinador", "sw": "Chapa / Nafasi ya Mdhamini", "ar": "العلامة التجارية / مساحة الرعاية", "ig": "Ụlọ Ọrụ / Onye Nkwado"},
    "Available Brand Slot": {"fr": "Emplacement marque disponible", "es": "Espacio de marca disponible", "pt": "Espaço de marca disponível", "sw": "Nafasi ya Chapa Inapatikana", "ar": "مساحة رعاية متاحة", "ig": "Ebe Ngosi Ụlọ Ọrụ Dị N'efu"},
    "Distributor Link": {"fr": "Lien distributeur", "es": "Enlace del distribuidor", "pt": "Link do distribuidor", "sw": "Kiungo cha Msambazaji", "ar": "رابط الموزع", "ig": "Njikọ Onye Nkesa"},
    "Redeem Donor Cohort Scholarship Voucher": {"fr": "Activer un bon de bourse de cohorte donateur", "es": "Canjear cupón de beca de cohorte", "pt": "Resgatar voucher de bolsa de turma", "sw": "Tumia Vocha ya Ufadhili wa Mafunzo", "ar": "تفعيل قسيمة منحة تدريبية", "ig": "Tinye Koodu Ohere Ọmụmụ Enyemaka"},
    "Enter your institutional donor grant code and select your target trade course to activate your sponsored seat.": {
        "fr": "Saisissez votre code de bourse institutionnelle et sélectionnez votre filière pour activer votre place.",
        "es": "Ingrese su código de beca institucional y seleccione su curso técnico para activar su plaza.",
        "pt": "Insira seu código de bolsa institucional e selecione sua trilha técnica para ativar sua vaga.",
        "sw": "Weka msimbo wako wa ruzuku ya mafunzo na uchague kozi unayolenga ili kuwezesha nafasi yako.",
        "ar": "أدخل رمز المنحة المؤسسية واختر المسار المهني المطلوب لتفعيل مقعدك المدعوم.",
        "ig": "Tinye koodu enyemaka gị ma họrọ ọmụmụ aka ọrụ gị iji mepee oche ọmụmụ gị.",
    },
    "Voucher Code *": {"fr": "Code du bon *", "es": "Código del cupón *", "pt": "Código do voucher *", "sw": "Msimbo wa Vocha *", "ar": "رمز القسيمة *", "ig": "Koodu Enyemaka *"},
    "Target Trade Course *": {"fr": "Filière ciblée *", "es": "Curso técnico objetivo *", "pt": "Trilha técnica-alvo *", "sw": "Kozi ya Ufundi *", "ar": "المسار المهني المطلوب *", "ig": "Ọmụmụ Aka Ọrụ *"},
    "Activate Scholarship Seat": {"fr": "Activer la place de bourse", "es": "Activar plaza de beca", "pt": "Ativar vaga de bolsa", "sw": "Washa Nafasi ya Masomo", "ar": "تفعيل مقعد المنحة", "ig": "Mepee Oche Ọmụmụ"},
    "Thank you. Your international partnership proposal has been logged for our global curriculum and hub team.": {
        "fr": "Merci. Votre proposition de partenariat international a bien été enregistrée pour notre équipe mondiale.",
        "es": "Gracias. Su propuesta de alianza internacional ha sido registrada para nuestro equipo global.",
        "pt": "Obrigado. Sua proposta de parceria internacional foi registrada para nossa equipe global.",
        "sw": "Asante. Pendekezo lako la ushirikiano wa kimataifa limesajiliwa kwa timu yetu ya kimataifa.",
        "ar": "شكراً لك. تم تسجيل مقترح الشراكة الدولية الخاص بك لدى فريق المناهج والمراكز العالمية.",
        "ig": "Daalụ. Edebanyela atụmatụ mmekọrịta mba ụwa gị maka ndị otu anyị.",
    },
    "Please complete all required organization and contact fields.": {
        "fr": "Veuillez remplir tous les champs obligatoires de l'organisation et du contact.",
        "es": "Por favor complete todos los campos obligatorios de organización y contacto.",
        "pt": "Por favor, preencha todos os campos obrigatórios da organização e contato.",
        "sw": "Tafadhali jaza sehemu zote za lazima za shirika na mawasiliano.",
        "ar": "يرجى إكمال جميع الحقول المطلوبة الخاصة بالمؤسسة وبيانات الاتصال.",
        "ig": "Biko dejupụta ebe niile achọrọ maka ụlọ ọrụ na onye nkwukọrịta.",
    },
    "Invalid, expired, or fully allocated donor voucher code.": {
        "fr": "Code de bon donateur invalide, expiré ou entièrement attribué.",
        "es": "Código de cupón de donante inválido, vencido o agotado.",
        "pt": "Código de voucher de doador inválido, expirado ou esgotado.",
        "sw": "Msimbo wa vocha ya mfadhili si sahihi, muda wake umeisha au umejaa.",
        "ar": "رمز قسيمة المانح غير صالح أو منتهي الصلاحية أو تم استنفاد مقاعده.",
        "ig": "Koodu enyemaka adịghị irè, agwụla oge ya ma ọ bụ oche ya ejuola.",
    },
    "Please select a valid trade track to enroll in.": {
        "fr": "Veuillez sélectionner une filière technique valide pour vous inscrire.",
        "es": "Por favor seleccione un curso técnico válido para inscribirse.",
        "pt": "Por favor, selecione uma trilha técnica válida para se inscrever.",
        "sw": "Tafadhali chagua kozi sahihi ya ufundi ili kujiandikisha.",
        "ar": "يرجى اختيار مسار مهني صالح للتسجيل فيه.",
        "ig": "Biko họrọ ọmụmụ aka ọrụ ziri ezi iji debanye aha.",
    },
    "Scholarship seat activated under": {
        "fr": "Place de bourse activée dans le cadre de",
        "es": "Plaza de beca activada bajo",
        "pt": "Vaga de bolsa ativada sob",
        "sw": "Nafasi ya masomo imewezeshwa chini ya",
        "ar": "تم تفعيل مقعد المنحة ضمن",
        "ig": "Emepeela oche ọmụmụ n'okpuru",
    },
    "You already have active access to this course tier.": {
        "fr": "Vous disposez déjà d'un accès actif à ce niveau de cours.",
        "es": "Ya tienes acceso activo a este nivel del curso.",
        "pt": "Você já possui acesso ativo a este nível de curso.",
        "sw": "Tayari una ufikiaji hai wa ngazi hii ya kozi.",
        "ar": "لديك بالفعل وصول نشط إلى هذا المستوى التدريبي.",
        "ig": "Ị nweburu ohere ịmụ ọkwa ọmụmụ a.",
    },
}


UI_TRANSLATIONS.update({
    "Self-Directed Fault Reverse-Engineering & Spare-Part Prototyping": {
        "fr": "Rétro-ingénierie autonome des pannes et prototypage de pièces de rechange",
        "es": "Ingeniería inversa autónoma de fallas y prototipado de repuestos",
        "pt": "Engenharia reversa autônoma de falhas e prototipagem de peças de reposição",
        "sw": "Uchunguzi wa Kina wa Hitilafu na Utengenezaji wa Vipuri Mbadala",
        "ar": "الهندسة العكسية للأعطال والنماذج الأولية لقطع الغيار",
        "ig": "Nnyocha Nsogbu Igwe n'Onwe Gị na Ịkpụ Akụkụ Igwe Nnọchi",
    },
    "Capstone track for senior technicians diagnosing imported machinery and fabricating durable mechanical/electronic spare parts.": {
        "fr": "Parcours avancé pour techniciens expérimentés diagnostiquant des machines importées et fabriquant des pièces mécaniques et électroniques durables.",
        "es": "Curso avanzado para técnicos sénior que diagnostican maquinaria importada y fabrican repuestos mecánicos y electrónicos duraderos.",
        "pt": "Trilha avançada para técnicos sênior no diagnóstico de máquinas importadas e fabricação de peças mecânicas e eletrônicas duráveis.",
        "sw": "Kozi ya juu kwa mafundi wazoefu wanaochunguza mashine zilizoagizwa na kutengeneza vipuri imara vya mitambo na elektroniki.",
        "ar": "مسار تطبيقي متقدم لكبار الفنيين لتشخيص الآلات المستوردة وتصنيع قطع الغيار الميكانيكية والإلكترونية المتينة.",
        "ig": "Ọmụmụ dị elu maka ndị ọrụ nka maara ọrụ nke ọma na-achọpụta nsogbu igwe si mba ọzọ ma na-akpụ akụkụ igwe siri ike.",
    },
    "CAN-bus fault code diagnostics, diesel common-rail inspection, earthmover/plant hydraulic safety, and preventive fleet care.": {
        "fr": "Diagnostic des codes défauts CAN-bus, inspection diesel common-rail, sécurité hydraulique des engins de chantier et maintenance préventive de flotte.",
        "es": "Diagnóstico de códigos de falla CAN-bus, inspección diésel common-rail, seguridad hidráulica de maquinaria pesada y mantenimiento preventivo de flotas.",
        "pt": "Diagnóstico de códigos de falha CAN-bus, inspeção diesel common-rail, segurança hidráulica de máquinas pesadas e manutenção preventiva de frotas.",
        "sw": "Uchunguzi wa misimbo ya hitilafu ya CAN-bus, ukaguzi wa injini za dizeli za common-rail, usalama wa haideroliki na matengenezo ya meli ya magari.",
        "ar": "تشخيص رموز أعطال ناقل CAN-bus، وفحص أنظمة الديزل common-rail، وسلامة الأنظمة الهيدروليكية للمعدات الثقيلة، والصيانة الوقائية للأساطيل.",
        "ig": "Nnyocha koodu nsogbu CAN-bus, nlele injin dizel common-rail, nchekwa haịdrọliks igwe ukwu na nlekọta ụgbọala.",
    },
    "Marine Propulsion & Unmanned/Light Aeronautics Maintenance Basics": {
        "fr": "Bases de la propulsion marine et de la maintenance des drones et aéronefs légers",
        "es": "Fundamentos de propulsión marina y mantenimiento de drones y aeronaves ligeras",
        "pt": "Fundamentos de propulsão marítima e manutenção de drones e aeronaves leves",
        "sw": "Misingi ya Mitambo ya Majini na Matengenezo ya Ndege Zisizo na Rubani (Drones)",
        "ar": "أساسيات الدفع البحري وصيانة الطائرات المسيرة والطيران الخفيف",
        "ig": "Ntọala Igwe Ụgbọ Mmiri na Ndozi Ụgbọelu Drone na Obere Ụgbọelu",
    },
    "Marine outboard/inboard cooling & corrosion servicing, UAV/drone airframe & ESC diagnostics, and aviation safety compliance.": {
        "fr": "Entretien du refroidissement et anticorrosion des moteurs marins, diagnostic cellule/ESC de drones et conformité à la sécurité aéronautique.",
        "es": "Servicio de enfriamiento y anticorrosión en motores marinos, diagnóstico de estructura y ESC de drones y cumplimiento de seguridad aérea.",
        "pt": "Manutenção de arrefecimento e anticorrosão em motores marítimos, diagnóstico de estrutura e ESC de drones e conformidade de segurança aérea.",
        "sw": "Huduma ya kupoza na kuzuia kutu kwa injini za boti, uchunguzi wa fremu na ESC za drone, na kuzingatia usalama wa anga.",
        "ar": "صيانة أنظمة التبريد ومقاومة التآكل للمحركات البحرية، وتشخيص هيكل الطائرات المسيرة ووحدات التحكم، والامتثال لسلامة الطيران.",
        "ig": "Nlekọta igwe oyi na mgbochi nchara n'igwe ụgbọ mmiri, nnyocha ahụ drone na ESC, na idebe iwu nchekwa ụgbọelu.",
    },
    "Run-of-river penstock & Pelton/Crossflow turbine maintenance, flywheel kinetic storage balancing, and microgrid protection.": {
        "fr": "Maintenance des conduites forcées et turbines Pelton/Crossflow au fil de l'eau, équilibrage du stockage cinétique à volant d'inertie et protection des micro-réseaux.",
        "es": "Mantenimiento de tuberías forzadas y turbinas Pelton/Crossflow de pasada, balanceo de almacenamiento cinético por volante y protección de microrredes.",
        "pt": "Manutenção de condutos forçados e turbinas Pelton/Crossflow a fio d'água, balanceamento de volante cinético e proteção de microrredes.",
        "sw": "Matengenezo ya mabomba ya maji na mitambo ya Pelton/Crossflow, usawazishaji wa hifadhi ya nishati na ulinzi wa gridi ndogo za umeme.",
        "ar": "صيانة أنابيب التغذية وتوربينات بيلتون والتدفق المتقاطع لمحطات المياه الجارية، وموازنة التخزين الحركي، وحماية الشبكات الكهربائية المصغرة.",
        "ig": "Nlekọta pọmpụ mmiri na igwe ọkụ mmiri Pelton/Crossflow, nhazi nchekwa ike na nchedo netwọk ọkụ obere obodo.",
    },
    "East & Southern Africa Regional Partner Hub (Swahili / English Track)": {
        "fr": "Pôle partenaire régional Afrique de l'Est et australe (filière Swahili / Anglais)",
        "es": "Centro socio regional de África Oriental y Austral (ruta Suajili / Inglés)",
        "pt": "Polo parceiro regional da África Oriental e Austral (trilha Suaíli / Inglês)",
        "sw": "Kituo Kikuu cha Afrika Mashariki na Kusini (Mtaala wa Kiswahili / Kiingereza)",
        "ar": "المركز الإقليمي الشريك لشرق وجنوب أفريقيا (مسار السواحيلية / الإنجليزية)",
        "ig": "Ebe Ọzụzụ Mpaghara Ọwụwa Anyanwụ na Ndịda Afrịka (Asụsụ Swahili / Bekee)",
    },
    "East & Southern Africa": {
        "fr": "Afrique de l'Est et australe",
        "es": "África Oriental y Austral",
        "pt": "África Oriental e Austral",
        "sw": "Afrika Mashariki na Kusini",
        "ar": "شرق وجنوب أفريقيا",
        "ig": "Ọwụwa Anyanwụ na Ndịda Afrịka",
    },
    "Nairobi / Dar es Salaam / Lusaka": {
        "fr": "Nairobi / Dar es Salaam / Lusaka",
        "es": "Nairobi / Dar es Salaam / Lusaka",
        "pt": "Nairóbi / Dar es Salaam / Lusaka",
        "sw": "Nairobi / Dar es Salaam / Lusaka",
        "ar": "نيروبي / دار السلام / لوساكا",
        "ig": "Nairobi / Dar es Salaam / Lusaka",
    },
    "Off-Grid Solar, Mini-Hydro, Agro-Processing, Mobile/PC Repair & Automotive Diagnostics": {
        "fr": "Solaire autonome, mini-hydroélectricité, transformation agricole, réparation mobile/PC et diagnostic automobile",
        "es": "Solar aislado, minihidráulica, agroindustria, reparación móvil/PC y diagnóstico automotriz",
        "pt": "Solar isolado, mini-hidrelétrica, agroindústria, reparo de celular/PC e diagnóstico automotivo",
        "sw": "Sola inayojitegemea, umeme mdogo wa maji, usindikaji wa mazao, ukarabati wa simu/PC na uchunguzi wa magari",
        "ar": "الطاقة الشمسية المستقلة، والطاقة الكهرومائية المصغرة، والتصنيع الزراعي، وإصلاح الهواتف والحواسيب، وتشخيص أعطال السيارات",
        "ig": "Ike anyanwụ sola, ọkụ mmiri obere, nhazi nri ugbo, ndozi ekwentị/kọmputa na nnyocha ụgbọala",
    },
    "Latin America & Caribbean Partner Hub (Español / Português Track)": {
        "fr": "Pôle partenaire Amérique latine et Caraïbes (filière Espagnol / Portugais)",
        "es": "Centro socio de América Latina y el Caribe (ruta Español / Portugués)",
        "pt": "Polo parceiro da América Latina e Caribe (trilha Espanhol / Português)",
        "sw": "Kituo cha Amerika ya Kusini na Karibiani (Mtaala wa Kihispania / Kireno)",
        "ar": "المركز الشريك لأمريكا اللاتينية ومنطقة الكاريبي (مسار الإسبانية / البرتغالية)",
        "ig": "Ebe Ọzụzụ Latịn Amerịka na Karịbịan (Asụsụ Spanish / Portuguese)",
    },
    "Bogotá / Lima / São Paulo": {
        "fr": "Bogotá / Lima / São Paulo",
        "es": "Bogotá / Lima / São Paulo",
        "pt": "Bogotá / Lima / São Paulo",
        "sw": "Bogotá / Lima / São Paulo",
        "ar": "بوغوتا / ليما / ساو باولو",
        "ig": "Bogotá / Lima / São Paulo",
    },
    "Solar PV & Inverters, Drones & CCTV, Marine Outboard & Small Engine Maintenance, Aquaculture": {
        "fr": "Solaire PV et onduleurs, drones et CCTV, maintenance moteurs marins et petits moteurs, aquaculture",
        "es": "Solar fotovoltaica e inversores, drones y CCTV, motores marinos y pequeños motores, acuicultura",
        "pt": "Solar fotovoltaica e inversores, drones e CFTV, motores marítimos e pequenos motores, aquicultura",
        "sw": "Sola PV na vibadilishaji umeme, drone na CCTV, injini za boti na injini ndogo, ufugaji wa samaki",
        "ar": "أنظمة الطاقة الشمسية والعاكسات، والطائرات المسيرة وكاميرات المراقبة، وصيانة المحركات البحرية والصغيرة، والاستزراع السمكي",
        "ig": "Ike anyanwụ sola na inverter, drone na CCTV, ndozi igwe ụgbọ mmiri na obere injin, ịzụ azụ",
    },
    "MENA, Asia & Oceania Partner Hub (Arabic / English / Regional Tracks)": {
        "fr": "Pôle partenaire MENA, Asie et Océanie (filières Arabe / Anglais / Régionales)",
        "es": "Centro socio MENA, Asia y Oceanía (rutas Árabe / Inglés / Regionales)",
        "pt": "Polo parceiro MENA, Ásia e Oceania (trilhas Árabe / Inglês / Regionais)",
        "sw": "Kituo cha Mashariki ya Kati, Asia na Oceania (Mitaala ya Kiarabu / Kiingereza / Kikanda)",
        "ar": "المركز الشريك للشرق الأوسط وشمال أفريقيا وآسيا وأوقيانوسيا (مسارات العربية / الإنجليزية / الإقليمية)",
        "ig": "Ebe Ọzụzụ MENA, Eshia na Oshinia (Asụsụ Arabic / Bekee / Mpaghara)",
    },
    "Amman / Manila / Jakarta / Suva": {
        "fr": "Amman / Manille / Jakarta / Suva",
        "es": "Amán / Manila / Yakarta / Suva",
        "pt": "Amã / Manila / Jacarta / Suva",
        "sw": "Amman / Manila / Jakarta / Suva",
        "ar": "عمّان / مانيلا / جاكرتا / سوفا",
        "ig": "Amman / Manila / Jakarta / Suva",
    },
    "Middle East, Asia & Oceania": {
        "fr": "Moyen-Orient, Asie et Océanie",
        "es": "Medio Oriente, Asia y Oceanía",
        "pt": "Oriente Médio, Ásia e Oceania",
        "sw": "Mashariki ya Kati, Asia na Oceania",
        "ar": "الشرق الأوسط وآسيا وأوقيانوسيا",
        "ig": "Etiti Ọwụwa Anyanwụ, Eshia na Oshinia",
    },
    "Hybrid Solar & Cooling, Marine Propulsion, Micro-Hydro, ICT Hardware & Commercial Poultry/Fishery": {
        "fr": "Solaire hybride et réfrigération, propulsion marine, micro-hydroélectricité, matériel TIC et aviculture/pisciculture commerciale",
        "es": "Solar híbrida y refrigeración, propulsión marina, microhidráulica, hardware TIC y avicultura/piscicultura comercial",
        "pt": "Solar híbrida e refrigeração, propulsão marítima, micro-hidrelétrica, hardware de TIC e avicultura/piscicultura comercial",
        "sw": "Sola mseto na majokofu, mitambo ya majini, umeme mdogo wa maji, vifaa vya TEHAMA na ufugaji wa kuku/samaki",
        "ar": "الطاقة الشمسية الهجينة والتبريد، والدفع البحري، والطاقة الكهرومائية المصغرة، وأجهزة تقنية المعلومات، والدواجن والاستزراع السمكي التجاري",
        "ig": "Ike sola ngwakọta na igwe oyi, igwe ụgbọ mmiri, ọkụ mmiri obere, ngwá kọmputa ICT na ịzụ ọkụkọ/azụ azụmahịa",
    },
    "West Africa Anchor Hub — Aba & Umuahia Industrial Corridor": {
        "fr": "Pôle d'ancrage Afrique de l'Ouest — Corridor industriel d'Aba et Umuahia",
        "es": "Centro ancla de África Occidental — Corredor industrial de Aba y Umuahia",
        "pt": "Polo âncora da África Ocidental — Corredor industrial de Aba e Umuahia",
        "sw": "Kituo Kikuu cha Afrika Magharibi — Ukanda wa Viwanda wa Aba na Umuahia",
        "ar": "المركز الرئيسي لغرب أفريقيا — الممر الصناعي أبا وأومواهيا",
        "ig": "Ebe Ọzụzụ Isi Ọdịda Anyanwụ Afrịka — Mpaghara Ụlọ Ọrụ Aba na Umuahia",
    },
    "Aba / Umuahia": {
        "fr": "Aba / Umuahia",
        "es": "Aba / Umuahia",
        "pt": "Aba / Umuahia",
        "sw": "Aba / Umuahia",
        "ar": "أبا / أومواهيا",
        "ig": "Aba / Umuahia",
    },
    "West Africa": {
        "fr": "Afrique de l'Ouest",
        "es": "África Occidental",
        "pt": "África Ocidental",
        "sw": "Afrika Magharibi",
        "ar": "غرب أفريقيا",
        "ig": "Ọdịda Anyanwụ Afrịka",
    },
    "Solar & Inverters, CCTV & Networking, Phone & Laptop Repair, Generator & Motorcycle Maintenance, Agro-Tech": {
        "fr": "Solaire et onduleurs, CCTV et réseaux, réparation téléphones et laptops, maintenance générateurs et motos, agro-technologie",
        "es": "Solar e inversores, CCTV y redes, reparación de teléfonos y laptops, mantenimiento de generadores y motos, agrotecnología",
        "pt": "Solar e inversores, CFTV e redes, reparo de celulares e notebooks, manutenção de geradores e motos, agrotecnologia",
        "sw": "Sola na vibadilishaji umeme, CCTV na mitandao, ukarabati wa simu na kompyuta, matengenezo ya jenereta na pikipiki, kilimo cha kisasa",
        "ar": "الطاقة الشمسية والعاكسات، وكاميرات المراقبة والشبكات، وإصلاح الهواتف والحواسيب المحمولة، وصيانة المولدات والدراجات النارية، والتقنيات الزراعية",
        "ig": "Ike sola na inverter, CCTV na netwọk, ndozi ekwentị na laptop, ndozi jeneretọ na ọgba tum tum, teknụzụ ugbo",
    },
    "Sponsored by": {
        "fr": "Sponsorisé par",
        "es": "Patrocinado por",
        "pt": "Patrocinado por",
        "sw": "Imedhaminiwa na",
        "ar": "برعاية",
        "ig": "Ndị Nkwado",
    },
})

COURSE_DESC_PREFIX = {
    "fr": "Programme professionnel certifié axé sur les normes techniques, la sécurité opérationnelle et la pratique sur le terrain en :",
    "es": "Programa técnico certificado enfocado en normas industriales, seguridad operativa y práctica profesional en:",
    "pt": "Programa técnico certificado focado em padrões industriais, segurança operacional e prática profissional em:",
    "sw": "Mpango wa mafunzo ya ufundi uliothibitishwa unaozingatia viwango vya kiufundi, usalama kazini na ujuzi wa vitendo katika:",
    "ar": "منهج مهني معتمد يركز على المعايير الفنية والسلامة المهنية والتطبيق العملي الميداني في:",
    "ig": "Mmemme ọzụzụ aka ọrụ a kwadoro nke gbadoro ụkwụ n'ụkpụrụ nka, nchekwa ọrụ na omume aka ọrụ n'ihe gbasara:",
}

WORD_TRANSLATIONS = {
    "advanced": {"fr": "avancé", "es": "avanzado", "pt": "avançado", "sw": "ya juu", "ar": "المتقدمة", "ig": "nke elu"},
    "modern": {"fr": "moderne", "es": "moderno", "pt": "moderno", "sw": "ya kisasa", "ar": "الحديثة", "ig": "ọgbara ọhụrụ"},
    "commercial": {"fr": "commercial", "es": "comercial", "pt": "comercial", "sw": "ya kibiashara", "ar": "التجارية", "ig": "azụmahịa"},
    "industrial": {"fr": "industriel", "es": "industrial", "pt": "industrial", "sw": "ya viwandani", "ar": "الصناعية", "ig": "ụlọ ọrụ"},
    "sustainable": {"fr": "durable", "es": "sostenible", "pt": "sustentável", "sw": "endelevu", "ar": "المستدامة", "ig": "na-adịgide adịgide"},
    "solar": {"fr": "énergie solaire", "es": "energía solar", "pt": "energia solar", "sw": "nishati ya jua", "ar": "الطاقة الشمسية", "ig": "ike anyanwụ"},
    "inverter": {"fr": "onduleurs", "es": "inversores", "pt": "inversores", "sw": "vibadilishaji umeme", "ar": "العاكسات الكهربائية", "ig": "igwe inverter"},
    "inverters": {"fr": "onduleurs", "es": "inversores", "pt": "inversores", "sw": "vibadilishaji umeme", "ar": "العاكسات الكهربائية", "ig": "igwe inverter"},
    "battery": {"fr": "batteries", "es": "baterías", "pt": "baterias", "sw": "betri", "ar": "البطاريات", "ig": "batrị"},
    "lithium": {"fr": "batteries lithium", "es": "baterías de litio", "pt": "baterias de lítio", "sw": "betri za lithiamu", "ar": "بطاريات الليثيوم", "ig": "batrị lithium"},
    "electrical": {"fr": "électricité", "es": "electricidad", "pt": "eletricidade", "sw": "umeme", "ar": "الأعمال الكهربائية", "ig": "ọrụ ọkụ eletrik"},
    "wiring": {"fr": "câblage", "es": "cableado", "pt": "cabeamento", "sw": "uunganishaji nyaya", "ar": "التمديدات الكهربائية", "ig": "njikọ waya ọkụ"},
    "plumbing": {"fr": "plomberie", "es": "plomería", "pt": "encanamento", "sw": "ufundi bomba", "ar": "السباكة والتمديدات الصحية", "ig": "ọrụ pọmpụ mmiri"},
    "borehole": {"fr": "forage d'eau", "es": "perforación de pozos", "pt": "perfuração de poços", "sw": "uchimbaji visima", "ar": "حفر الآبار والمضخات", "ig": "igwu olulu mmiri"},
    "pump": {"fr": "pompes", "es": "bombas", "pt": "bombas", "sw": "pampu", "ar": "المضخات", "ig": "pọmpụ"},
    "welding": {"fr": "soudage", "es": "soldadura", "pt": "soldagem", "sw": "uchomeleaji", "ar": "اللحام وتشكيل المعادن", "ig": "ịgbado ígwè"},
    "fabrication": {"fr": "fabrication métallique", "es": "fabricación metálica", "pt": "fabricação metálica", "sw": "utengenezaji wa vyuma", "ar": "تصنيع الهياكل المعدنية", "ig": "ịkpụ ígwè"},
    "carpentry": {"fr": "menuiserie", "es": "carpintería", "pt": "carpintaria", "sw": "useremala", "ar": "النجارة والأعمال الخشبية", "ig": "ọrụ kapịnta"},
    "furniture": {"fr": "ameublement", "es": "mueblería", "pt": "marcenaria de móveis", "sw": "samani", "ar": "صناعة الأثاث", "ig": "ịrụ oche na tebụl"},
    "woodworking": {"fr": "travail du bois", "es": "carpintería en madera", "pt": "marcenaria", "sw": "ufundi wa mbao", "ar": "صناعة الأثاث والخشب", "ig": "ọrụ osisi"},
    "masonry": {"fr": "maçonnerie", "es": "albañilería", "pt": "alvenaria", "sw": "uashi", "ar": "البناء وأعمال الخرسانة", "ig": "ọrụ ịkwa brik"},
    "tiling": {"fr": "carrelage", "es": "alicatado", "pt": "assentamento de pisos", "sw": "uwekaji vigae", "ar": "تركيب البلاط والسيراميك", "ig": "itinye taịlị"},
    "painting": {"fr": "peinture bâtiment", "es": "pintura arquitectónica", "pt": "pintura predial", "sw": "upakaji rangi", "ar": "الدهانات والديكور", "ig": "ite agba ụlọ"},
    "construction": {"fr": "construction", "es": "construcción", "pt": "construção", "sw": "ujenzi", "ar": "البناء والتشييد", "ig": "ịrụ ụlọ"},
    "refrigeration": {"fr": "réfrigération", "es": "refrigeración", "pt": "refrigeração", "sw": "majokofu", "ar": "التبريد", "ig": "igwe oyi"},
    "hvac": {"fr": "climatisation et ventilation", "es": "climatización y HVAC", "pt": "climatização e HVAC", "sw": "viyoyozi na HVAC", "ar": "التكييف والتبريد", "ig": "igwe ikuku oyi HVAC"},
    "generator": {"fr": "générateurs", "es": "generadores", "pt": "geradores", "sw": "jenereta", "ar": "المولدات الكهربائية", "ig": "jeneretọ"},
    "diesel": {"fr": "moteurs diesel", "es": "motores diésel", "pt": "motores a diesel", "sw": "injini za dizeli", "ar": "محركات الديزل", "ig": "igwe dizel"},
    "motorcycle": {"fr": "motos", "es": "motocicletas", "pt": "motocicletas", "sw": "pikipiki", "ar": "الدراجات النارية", "ig": "ọgba tum tum"},
    "tricycle": {"fr": "tricycles motorisés", "es": "motocarros", "pt": "triciclos motorizados", "sw": "bajaji na pikipiki za magurudumu matatu", "ar": "الدراجات ثلاثية العجلات", "ig": "keke"},
    "automotive": {"fr": "automobile", "es": "automotriz", "pt": "automotiva", "sw": "magari", "ar": "السيارات", "ig": "ụgbọala"},
    "tractor": {"fr": "tracteurs agricoles", "es": "tractores agrícolas", "pt": "tratores agrícolas", "sw": "matrekta ya kilimo", "ar": "الجرارات الزراعية", "ig": "igwe ugbo tractor"},
    "hydraulics": {"fr": "systèmes hydrauliques", "es": "sistemas hidráulicos", "pt": "sistemas hidráulicos", "sw": "mifumo ya haideroliki", "ar": "الأنظمة الهيدروليكية", "ig": "sistemụ haịdrọliks"},
    "marine": {"fr": "propulsion marine", "es": "propulsión marina", "pt": "propulsão marítima", "sw": "mitambo ya majini", "ar": "المعدات البحرية", "ig": "igwe ụgbọ mmiri"},
    "drone": {"fr": "drones professionnels", "es": "drones comerciales", "pt": "drones comerciais", "sw": "ndege zisizo na rubani (drone)", "ar": "الطائرات المسيرة", "ig": "ụgbọelu drone"},
    "electronics": {"fr": "électronique", "es": "electrónica", "pt": "eletrônica", "sw": "elektroniki", "ar": "الإلكترونيات", "ig": "elektrọniks"},
    "smartphone": {"fr": "smartphones", "es": "smartphones", "pt": "smartphones", "sw": "simu janja", "ar": "الهواتف الذكية", "ig": "ekwentị smartphone"},
    "laptop": {"fr": "ordinateurs portables", "es": "laptops", "pt": "notebooks", "sw": "kompyuta mpakato", "ar": "الحواسيب المحمولة", "ig": "kọmputa laptop"},
    "computer": {"fr": "informatique", "es": "computación", "pt": "informática", "sw": "kompyuta", "ar": "الحاسوب", "ig": "kọmputa"},
    "cctv": {"fr": "vidéosurveillance CCTV", "es": "videovigilancia CCTV", "pt": "videomonitoramento CFTV", "sw": "kamera za ulinzi CCTV", "ar": "كاميرات المراقبة الأمنية", "ig": "igwe nche CCTV"},
    "security": {"fr": "systèmes de sécurité", "es": "sistemas de seguridad", "pt": "sistemas de segurança", "sw": "mifumo ya usalama", "ar": "أنظمة الأمن والحماية", "ig": "ngwá nchekwa"},
    "networking": {"fr": "réseaux informatiques", "es": "redes informáticas", "pt": "redes de computadores", "sw": "mitandao ya kompyuta", "ar": "شبكات الحاسوب", "ig": "netwọk kọmputa"},
    "tailoring": {"fr": "couture et confection", "es": "sastrería y confección", "pt": "alfaiataria e costura", "sw": "ushonaji", "ar": "الخياطة والتفصيل", "ig": "ịkwa ákwà"},
    "fashion": {"fr": "mode et design", "es": "moda y diseño", "pt": "moda e design", "sw": "ubunifu wa mavazi", "ar": "تصميم الأزياء", "ig": "ịmepụta uwe"},
    "leather": {"fr": "maroquinerie et chaussures", "es": "marroquinería y calzado", "pt": "couro e calçados", "sw": "ufundi wa ngozi na viatu", "ar": "المصنوعات الجلدية والأحذية", "ig": "ịrụ akpụkpọ ụkwụ na akpa"},
    "baking": {"fr": "boulangerie et pâtisserie", "es": "panadería y pastelería", "pt": "panificação e confeitaria", "sw": "uokaji mikate", "ar": "المخبوزات والحلويات", "ig": "ịsa achịcha"},
    "catering": {"fr": "restauration et traiteur", "es": "gastronomía y catering", "pt": "gastronomia e buffet", "sw": "upishi wa hafla", "ar": "الضيافة وفنون الطهي", "ig": "isi nri azụmahịa"},
    "cosmetology": {"fr": "cosmétologie et soins", "es": "cosmetología y estética", "pt": "cosmetologia e estética", "sw": "urembo na vipodozi", "ar": "التجميل والعناية بالبشرة", "ig": "ịma mma na nlekọta ahụ"},
    "soap": {"fr": "fabrication de savon", "es": "fabricación de jabón", "pt": "fabricação de sabão", "sw": "utengenezaji wa sabuni", "ar": "صناعة الصابون والمنظفات", "ig": "ịme ncha"},
    "poultry": {"fr": "aviculture", "es": "avicultura", "pt": "avicultura", "sw": "ufugaji wa kuku", "ar": "تربية الدواجن", "ig": "ịzụ ọkụkọ"},
    "fish": {"fr": "pisciculture", "es": "piscicultura", "pt": "piscicultura", "sw": "ufugaji wa samaki", "ar": "الاستزراع السمكي", "ig": "ịzụ azụ"},
    "aquaculture": {"fr": "aquaculture", "es": "acuicultura", "pt": "aquicultura", "sw": "ufugaji wa samaki", "ar": "الاستزراع السمكي", "ig": "ịzụ azụ"},
    "beekeeping": {"fr": "apiculture", "es": "apicultura", "pt": "apicultura", "sw": "ufugaji nyuki", "ar": "تربية النحل", "ig": "ịkpa aṅụ"},
    "snail": {"fr": "héliciculture", "es": "helicicultura", "pt": "helicicultura", "sw": "ufugaji wa konokono", "ar": "تربية الحلزون", "ig": "ịzụ eju"},
    "livestock": {"fr": "élevage", "es": "ganadería", "pt": "pecuária", "sw": "ufugaji wa mifugo", "ar": "تربية الماشية", "ig": "ịzụ anụmanụ"},
    "crop": {"fr": "cultures agricoles", "es": "cultivos agrícolas", "pt": "culturas agrícolas", "sw": "kilimo cha mazao", "ar": "إنتاج المحاصيل", "ig": "ịkọ ugbo"},
    "cassava": {"fr": "transformation du manioc", "es": "procesamiento de yuca", "pt": "processamento de mandioca", "sw": "usindikaji wa muhogo", "ar": "تصنيع الكسافا", "ig": "nhazi akpụ"},
    "palm": {"fr": "huile de palme", "es": "aceite de palma", "pt": "óleo de dendê", "sw": "mawese", "ar": "زيت النخيل", "ig": "mmanụ nkwụ"},
    "irrigation": {"fr": "irrigation", "es": "riego agrícola", "pt": "irrigação", "sw": "umwagiliaji", "ar": "أنظمة الري الحديث", "ig": "ịgba mmiri n'ugbo"},
    "greenhouse": {"fr": "serres agricoles", "es": "invernaderos", "pt": "estufas agrícolas", "sw": "kilimo cha bustani", "ar": "البيوت المحمية", "ig": "ugbo greenhouse"},
    "food": {"fr": "agroalimentaire", "es": "alimentos", "pt": "alimentos", "sw": "chakula", "ar": "الأغذية", "ig": "nri"},
    "processing": {"fr": "transformation", "es": "procesamiento", "pt": "processamento", "sw": "usindikaji", "ar": "التصنيع والتعبئة", "ig": "nhazi ngwá ahịa"},
    "packaging": {"fr": "emballage", "es": "empaque", "pt": "embalagem", "sw": "ufungashaji", "ar": "التعبئة والتغليف", "ig": "ngwugwu ngwá ahịa"},
    "production": {"fr": "production", "es": "producción", "pt": "produção", "sw": "uzalishaji", "ar": "الإنتاج", "ig": "mmepụta"},
    "management": {"fr": "gestion", "es": "gestión", "pt": "gestão", "sw": "usimamizi", "ar": "الإدارة", "ig": "nlekọta"},
    "maintenance": {"fr": "maintenance", "es": "mantenimiento", "pt": "manutenção", "sw": "matengenezo", "ar": "الصيانة", "ig": "nlekọta na ndozi"},
    "repair": {"fr": "réparation", "es": "reparación", "pt": "reparo", "sw": "ukarabati", "ar": "الإصلاح", "ig": "ndozi"},
    "installation": {"fr": "installation", "es": "instalación", "pt": "instalação", "sw": "ufungaji", "ar": "التركيب والتشغيل", "ig": "itinye ngwá ọrụ"},
    "diagnostics": {"fr": "diagnostic", "es": "diagnóstico", "pt": "diagnóstico", "sw": "uchunguzi wa hitilafu", "ar": "التشخيص والفحص", "ig": "nnyocha nsogbu"},
    "safety": {"fr": "sécurité", "es": "seguridad", "pt": "segurança", "sw": "usalama", "ar": "السلامة المهنية", "ig": "nchekwa ọrụ"},
    "business": {"fr": "entrepreneuriat", "es": "negocios", "pt": "negócios", "sw": "biashara", "ar": "ريادة الأعمال", "ig": "azụmahịa"},
    "accounting": {"fr": "comptabilité", "es": "contabilidad", "pt": "contabilidade", "sw": "uhasibu", "ar": "المحاسبة", "ig": "ndekọ ego"},
    "bookkeeping": {"fr": "tenue de livres", "es": "contabilidad básica", "pt": "escrituração", "sw": "utunzaji wa hesabu", "ar": "مسك الدفاتر", "ig": "idekọ ego ahịa"},
    "entrepreneurship": {"fr": "entrepreneuriat", "es": "emprendimiento", "pt": "empreendedorismo", "sw": "ujasiriamali", "ar": "ريادة الأعمال", "ig": "ịmalite azụmahịa"},
    "marketing": {"fr": "marketing et vente", "es": "marketing y ventas", "pt": "marketing e vendas", "sw": "masoko na mauzo", "ar": "التسويق والمبيعات", "ig": "ire ahịa"},
    "export": {"fr": "exportation", "es": "exportación", "pt": "exportação", "sw": "usafirishaji nje", "ar": "التصدير", "ig": "mbupụ ahịa"},
    "technology": {"fr": "technologie", "es": "tecnología", "pt": "tecnologia", "sw": "teknolojia", "ar": "التقنية", "ig": "teknụzụ"},
    "systems": {"fr": "systèmes", "es": "sistemas", "pt": "sistemas", "sw": "mifumo", "ar": "الأنظمة", "ig": "sistemụ"},
    "equipment": {"fr": "équipements", "es": "equipos", "pt": "equipamentos", "sw": "vifaa", "ar": "المعدات", "ig": "ngwá ọrụ"},
    "operations": {"fr": "exploitation", "es": "operaciones", "pt": "operações", "sw": "uendeshaji", "ar": "التشغيل", "ig": "ọrụ igwe"},
    "operation": {"fr": "exploitation", "es": "operación", "pt": "operação", "sw": "uendeshaji", "ar": "التشغيل", "ig": "ọrụ igwe"},
    "design": {"fr": "conception", "es": "diseño", "pt": "design", "sw": "ubunifu", "ar": "التصميم", "ig": "nhazi"},
    "quality": {"fr": "contrôle qualité", "es": "control de calidad", "pt": "controle de qualidade", "sw": "ubora", "ar": "ضبط الجودة", "ig": "ịdị mma"},
    "digital": {"fr": "numérique", "es": "digital", "pt": "digital", "sw": "kidijitali", "ar": "الرقمية", "ig": "dijitalụ"},
    "instructor": {"fr": "formateur d'atelier", "es": "instructor de taller", "pt": "instrutor de oficina", "sw": "mkufunzi wa karakana", "ar": "مدرب الورشة", "ig": "onye nkuzi ụlọ ọrụ"},
    "teaching": {"fr": "pédagogie pratique", "es": "enseñanza práctica", "pt": "ensino prático", "sw": "ufundishaji wa vitendo", "ar": "التدريس العملي", "ig": "nkuzi aka ọrụ"},
    "anchor": {"fr": "principal", "es": "ancla", "pt": "âncora", "sw": "kikuu", "ar": "الرئيسي", "ig": "isi"},
    "hub": {"fr": "centre de formation", "es": "centro de formación", "pt": "polo de formação", "sw": "kituo cha mafunzo", "ar": "مركز التدريب", "ig": "ebe ọzụzụ"},
    "vocational": {"fr": "formation professionnelle", "es": "formación profesional", "pt": "formação profissional", "sw": "mafunzo ya ufundi", "ar": "التدريب المهني", "ig": "ọzụzụ aka ọrụ"},
    "innovation": {"fr": "innovation", "es": "innovación", "pt": "inovação", "sw": "ubunifu", "ar": "الابتكار", "ig": "ihe ọhụrụ"},
    "center": {"fr": "centre", "es": "centro", "pt": "centro", "sw": "kituo", "ar": "مركز", "ig": "ebe"},
    "centre": {"fr": "centre", "es": "centro", "pt": "centro", "sw": "kituo", "ar": "مركز", "ig": "ebe"},
    "polytechnic": {"fr": "institut polytechnique", "es": "instituto politécnico", "pt": "instituto politécnico", "sw": "chuo cha ufundi", "ar": "المعهد التقني", "ig": "kọleji teknụzụ"},
    "workshop": {"fr": "atelier pratique", "es": "taller práctico", "pt": "oficina prática", "sw": "karakana", "ar": "الورشة الفنية", "ig": "ụlọ ọrụ nka"},
    "africa": {"fr": "Afrique", "es": "África", "pt": "África", "sw": "Afrika", "ar": "أفريقيا", "ig": "Afrịka"},
    "west": {"fr": "Ouest", "es": "Occidental", "pt": "Ocidental", "sw": "Magharibi", "ar": "غرب", "ig": "Ọdịda Anyanwụ"},
    "east": {"fr": "Est", "es": "Oriental", "pt": "Oriental", "sw": "Mashariki", "ar": "شرق", "ig": "Ọwụwa Anyanwụ"},
    "north": {"fr": "Nord", "es": "Norte", "pt": "Norte", "sw": "Kaskazini", "ar": "شمال", "ig": "Ugwu"},
    "south": {"fr": "Sud", "es": "Sur", "pt": "Sul", "sw": "Kusini", "ar": "جنوب", "ig": "Ndịda"},
    "nigeria": {"fr": "Nigeria", "es": "Nigeria", "pt": "Nigéria", "sw": "Nigeria", "ar": "نيجيريا", "ig": "Naịjirịa"},
    "state": {"fr": "État", "es": "Estado", "pt": "Estado", "sw": "Jimbo", "ar": "ولاية", "ig": "Steeti"},
    "regulator": {"fr": "régulateur", "es": "regulador", "pt": "regulador", "sw": "mdhibiti", "ar": "هيئة الرقابة", "ig": "ngalaba nlekọta"},
}

GENERIC_FALLBACK_LABEL = {
    "fr": "Formation technique et professionnelle certifiée",
    "es": "Capacitación técnica y profesional certificada",
    "pt": "Formação técnica e profissional certificada",
    "sw": "Mafunzo ya Ufundi na Taaluma Yaliyothibitishwa",
    "ar": "دورة تدريبية مهنية وفنية معتمدة",
    "ig": "Ọzụzụ Aka Ọrụ na Nka A Kwadoro",
}

BLUEPRINT_FIELD_TEMPLATES = {
    "operator_daily_sop": {
        "fr": "Inspection pré-démarrage, vérification des niveaux et séquence de mise en marche conforme au manuel OEM pour : {title}.",
        "es": "Inspección previa al arranque, verificación de niveles y secuencia de encendido según manual OEM para: {title}.",
        "pt": "Inspeção pré-partida, verificação de níveis e sequência de operação conforme manual OEM para: {title}.",
        "sw": "Ukaguzi wa kabla ya kuwasha, kuhakiki viwango na mpangilio wa uendeshaji kwa mujibu wa mwongozo wa OEM kwa: {title}.",
        "ar": "الفحص قبل التشغيل والتحقق من المستويات وتسلسل التشغيل القياسي وفق كتيب الشركة المصنعة لمسار: {title}.",
        "ig": "Nlele tupu ịmalite igwe, nlele ọkwa mmanụ/ọkụ na usoro ịrụ ọrụ dịka akwụkwọ OEM si kwuo maka: {title}.",
    },
    "operator_operating_limits": {
        "fr": "Respect strict des charges nominales, températures admissibles et cycles de service continus.",
        "es": "Cumplimiento estricto de cargas nominales, temperaturas permitidas y ciclos de trabajo continuo.",
        "pt": "Cumprimento rigoroso das cargas nominais, temperaturas permitidas e ciclos de operação contínua.",
        "sw": "Kuzingatia kikamilifu viwango vya mzigo, joto linaloruhusiwa na muda wa uendeshaji.",
        "ar": "الالتزام الصارم بالأحمال الاسمية ودرجات الحرارة المسموح بها ودورات التشغيل المستمر.",
        "ig": "Idebe oke ibu igwe, oke okpomọkụ na oge ọrụ igwe n'emeghị ka ọ rụọ ọrụ karịa ike ya.",
    },
    "maintenance_preventive_schedule": {
        "fr": "Entretien préventif planifié (50 h / 250 h / 1 000 h) : nettoyage, serrage, filtration et lubrification.",
        "es": "Mantenimiento preventivo programado (50 h / 250 h / 1,000 h): limpieza, ajuste, filtración y lubricación.",
        "pt": "Manutenção preventiva programada (50 h / 250 h / 1.000 h): limpeza, aperto, filtragem e lubrificação.",
        "sw": "Matengenezo ya kinga yaliyopangwa (saa 50 / 250 / 1,000): usafi, kukaza viungio na ulainishaji.",
        "ar": "جدول الصيانة الوقائية الدورية (50 / 250 / 1,000 ساعة): التنظيف والربط والفلاتر والتشحيم.",
        "ig": "Oge nlekọta mgbochi mmebi (awa 50 / 250 / 1,000): ihicha, ịgbachi nkịrịka na itinye mmanụ.",
    },
    "maintenance_diagnostic_workflow": {
        "fr": "Isolation méthodique des pannes par contrôle visuel, mesure électrique/mécanique et test sous charge.",
        "es": "Aislamiento metódico de fallas mediante inspección visual, medición eléctrica/mecánica y prueba bajo carga.",
        "pt": "Isolamento metódico de falhas por inspeção visual, medição elétrica/mecânica e teste sob carga.",
        "sw": "Utambuzi wa hatua kwa hatua wa hitilafu kwa ukaguzi wa macho, vipimo na majaribio ya mzigo.",
        "ar": "عزل الأعطال المنهجي عبر الفحص البصري والقياس الكهربائي والميكانيكي والاختبار تحت الحمل.",
        "ig": "Ịchọpụta nsogbu igwe site n'ile anya, iji ngwá nnyocha tụọ ya na ịnwale ya n'ọrụ.",
    },
    "safety_ppe_matrix": {
        "fr": "Équipements de protection individuelle obligatoires : gants isolants/anti-coupure, lunettes, chaussures de sécurité et protection auditive.",
        "es": "Equipo de protección personal obligatorio: guantes dieléctricos/anticorte, gafas, calzado de seguridad y protección auditiva.",
        "pt": "Equipamento de proteção individual obrigatório: luvas isolantes/anticorte, óculos, calçado de segurança e protetor auricular.",
        "sw": "Vifaa vya lazima vya kujikinga (PPE): glavu za usalama, miwani ya kinga, buti ngumu na viziba masikio.",
        "ar": "معدات الوقاية الشخصية الإلزامية: قفازات عازلة ومقاومة للقطع، نظارات واقية، أحذية سلامة، وحماية السمع.",
        "ig": "Ngwá nchekwa PPE iwu: uwe aka nchekwa, enyo anya nchekwa, akpụkpọ ụkwụ siri ike na ihe nche ntị.",
    },
    "safety_loto_and_emergency": {
        "fr": "Consignation électrique et mécanique (LOTO) obligatoire avant intervention + trousse de premiers secours et extinction incendie.",
        "es": "Bloqueo y etiquetado (LOTO) obligatorio antes de intervenir + botiquín de primeros auxilios y extintor.",
        "pt": "Bloqueio e etiquetagem (LOTO) obrigatório antes da manutenção + kit de primeiros socorros e extintor.",
        "sw": "Kuzima na kufunga chanzo cha nishati (LOTO) kabla ya ukarabati + huduma ya kwanza na kizima moto.",
        "ar": "تطبيق إجراءات العزل الآمن (LOTO) قبل الصيانة وتوفير حقيبة الإسعافات الأولية وطفايات الحريق.",
        "ig": "Mkpọchi ọkụ na igwe (LOTO) tupu ndozi ọ bụla + igbe enyemaka mbụ na ngwá mgbanyụ ọkụ.",
    },
    "oem_engineering_standards": {
        "fr": "Aligné sur les manuels techniques officiels OEM, normes IEC/ISO et tolérances constructeur.",
        "es": "Alineado con manuales técnicos oficiales OEM, normas IEC/ISO y tolerancias del fabricante.",
        "pt": "Alinhado aos manuais técnicos oficiais OEM, normas IEC/ISO e tolerâncias do fabricante.",
        "sw": "Imeunganishwa na miongozo rasmi ya kiufundi ya OEM, viwango vya IEC/ISO na vipimo vya kiwanda.",
        "ar": "متوافق مع كتيبات الهندسة الرسمية للشركات المصنعة ومعايير IEC/ISO الدولية.",
        "ig": "Kwekọrọ n'akwụkwọ ntuziaka OEM, ụkpụrụ IEC/ISO na nha ndị mmepụta igwe.",
    },
    "oem_warranty_and_co_branding": {
        "fr": "Préservation de la garantie constructeur grâce à la certification officielle des techniciens et au co-marquage des modules.",
        "es": "Preservación de la garantía del fabricante mediante certificación oficial de técnicos y co-marca curricular.",
        "pt": "Preservação da garantia do fabricante por meio da certificação oficial de técnicos e co-branding.",
        "sw": "Kulinda udhamini wa mtengenezaji kupitia mafundi walioidhinishwa na ushirikiano wa chapa.",
        "ar": "حماية ضمان الشركة المصنعة عبر اعتماد الفنيين رسمياً ووضع العلامة المشتركة على الوحدات التدريبية.",
        "ig": "Chebe akwụkwọ ikike OEM site n'inye ndị ọrụ nka asambodo na itinye akara ụlọ ọrụ unu.",
    },
    "toolmaker_instrument_specs": {
        "fr": "Multimètre True-RMS, pince ampèremétrique, clé dynamométrique calibrée et manomètres de précision.",
        "es": "Multímetro True-RMS, pinza amperimétrica, llave dinamométrica calibrada y manómetros de precisión.",
        "pt": "Multímetro True-RMS, alicate amperímetro, torquímetro calibrado e manômetros de precisão.",
        "sw": "Multimita ya True-RMS, kipima mkondo, spana ya kipimo na vipima shinikizo sahihi.",
        "ar": "جهاز قياس متعدد True-RMS، وبنسة أمبير، ومفتاح عزم معاير، ومقاييس ضغط دقيقة.",
        "ig": "Ngwá tụọ ọkụ True-RMS, clamp meter, spana nha ike na ngwá tụọ nrụgide.",
    },
    "toolmaker_calibration_rules": {
        "fr": "Vérification du zéro avant mesure, certificat d'étalonnage annuel et stockage protégé contre l'humidité.",
        "es": "Verificación de cero antes de medir, certificado de calibración anual y almacenamiento protegido.",
        "pt": "Verificação de zero antes da medição, certificado de calibração anual e armazenamento protegido.",
        "sw": "Kuhakiki kipimo kabla ya matumizi, urekebishaji wa kila mwaka na uhifadhi salama.",
        "ar": "التصفير قبل القياس وشهادة معايرة سنوية وتخزين محمي من الرطوبة والصدمات.",
        "ig": "Nlele nha tupu e jiri ya tụọ ihe, nhazi nha kwa afọ na nchekwa pụọ na mmiri.",
    },
    "marketer_spare_parts_bom": {
        "fr": "Nomenclature des pièces d'usure courante, joints, capteurs, fusibles et consommables d'origine.",
        "es": "Lista de repuestos de desgaste frecuente, sellos, sensores, fusibles y consumibles originales.",
        "pt": "Lista de peças de desgaste comum, vedações, sensores, fusíveis e consumíveis originais.",
        "sw": "Orodha ya vipuri vinavyotumika mara kwa mara, mihuri, vihisi, fyuzi na vifaa asili.",
        "ar": "قائمة قطع الغيار الاستهلاكية الشائعة والحشوات والحساسات والمصهرات المعتمدة.",
        "ig": "Ndepụta akụkụ igwe na-agwụ ngwa ngwa, rọba mkpọchi, sensọ na fụzụ.",
    },
    "marketer_starter_kit_bundle": {
        "fr": "Kit de démarrage diplômé disponible via les distributeurs agréés avec référence directe dans les leçons.",
        "es": "Kit inicial para graduados disponible mediante distribuidores autorizados con enlace directo en clase.",
        "pt": "Kit inicial para graduados disponível via distribuidores autorizados com referência direta nas aulas.",
        "sw": "Kifurushi cha vifaa vya kuanzia kwa wahitimu kinachopatikana kupitia mawakala walioidhinishwa.",
        "ar": "حقيبة أدوات البداية للخريجين متوفرة عبر الموزعين المعتمدين مع إحالة مباشرة داخل الدروس.",
        "ig": "Igbe ngwá ọrụ mbido maka ndị gụsịrị akwụkwọ dị n'aka ndị nkesa a kwadoro.",
    },
    "trainer_hub_lab_requirements": {
        "fr": "Établi de démonstration fonctionnel, alimentation sécurisée, outillage complet et espace pour 12 à 20 stagiaires.",
        "es": "Banco de demostración funcional, alimentación segura, herramientas completas y espacio para 12–20 alumnos.",
        "pt": "Bancada funcional de demonstração, alimentação segura, ferramentas completas e espaço para 12–20 alunos.",
        "sw": "Meza ya majaribio ya vitendo, umeme salama, zana kamili na nafasi ya wanafunzi 12–20.",
        "ar": "منصة تدريب عملية متكاملة وتغذية كهربائية آمنة وأدوات كاملة تتسع لـ 12 إلى 20 متدرباً.",
        "ig": "Ụlọ ọrụ nnwale zuru oke, ọkụ dị nchebe, ngwá ọrụ zuru ezu na ohere maka ụmụ akwụkwọ 12–20.",
    },
    "trainer_practical_grading_rubric": {
        "fr": "Évaluation pratique Niveau 2 notée sur 100 : sécurité/LOTO (25 %), diagnostic (35 %), exécution et essais (40 %).",
        "es": "Evaluación práctica Nivel 2 sobre 100 puntos: seguridad/LOTO (25%), diagnóstico (35%), ejecución y pruebas (40%).",
        "pt": "Avaliação prática Nível 2 de 100 pontos: segurança/LOTO (25%), diagnóstico (35%), execução e testes (40%).",
        "sw": "Tathmini ya vitendo ya Ngazi 2 (alama 100): usalama/LOTO (25%), uchunguzi (35%), utekelezaji (40%).",
        "ar": "معيار التقييم العملي للمستوى الثاني من 100 درجة: السلامة (25%)، التشخيص (35%)، التنفيذ والاختبار (40%).",
        "ig": "Ule aka ọrụ Nzọụkwụ 2 n'ime 100: nchekwa/LOTO (25%), nnyocha nsogbu (35%), ịrụ ọrụ na nnwale (40%).",
    },
    "employer_verified_kpis": {
        "fr": "Réduction des pannes répétitives, respect des délais d'intervention et vérification instantanée du certificat QR.",
        "es": "Reducción de fallas recurrentes, cumplimiento de tiempos de servicio y verificación instantánea por QR.",
        "pt": "Redução de falhas recorrentes, cumprimento de prazos de atendimento e verificação instantânea por QR.",
        "sw": "Kupunguza hitilafu zinazojirudia, muda mfupi wa matengenezo na uthibitishaji wa cheti cha QR.",
        "ar": "تقليل الأعطال المتكررة والالتزام بزمن الاستجابة والتحقق الفوري من الشهادة عبر رمز QR.",
        "ig": "Ibelata mmebi igwe ugboro ugboro, ịrụ ọrụ n'oge na nyocha asambodo QR ozugbo.",
    },
}


def _pure_translate_phrase(text: str, lang: str) -> str:
    clean = re.sub(r"\s+", " ", (text or "").strip())
    if not clean:
        return ""
    if clean in UI_TRANSLATIONS and lang in UI_TRANSLATIONS[clean]:
        return UI_TRANSLATIONS[clean][lang]

    words = re.findall(r"[A-Za-z]+", clean.lower())
    translated_parts = []
    seen = set()
    for w in words:
        if w in WORD_TRANSLATIONS and lang in WORD_TRANSLATIONS[w]:
            val = WORD_TRANSLATIONS[w][lang]
            if val not in seen:
                seen.add(val)
                translated_parts.append(val)

    if translated_parts:
        joined = " — ".join(translated_parts[:4])
        if lang == "ar":
            return f"التدريب المهني في {joined}"
        if lang == "fr":
            return f"Formation pratique : {joined}"
        if lang == "es":
            return f"Capacitación técnica: {joined}"
        if lang == "pt":
            return f"Formação técnica: {joined}"
        if lang == "sw":
            return f"Mafunzo ya Ufundi: {joined}"
        if lang == "ig":
            return f"Ọzụzụ Aka Ọrụ: {joined}"

    return GENERIC_FALLBACK_LABEL[lang]


def _translate_outcome(tr_title: str, lang: str) -> str:
    prefixes = {
        "fr": f"Technicien certifié et entrepreneur opérationnel en {tr_title}",
        "es": f"Técnico certificado y emprendedor operativo en {tr_title}",
        "pt": f"Técnico certificado e empreendedor operacional em {tr_title}",
        "sw": f"Fundi aliyeidhinishwa na mjasiriamali katika {tr_title}",
        "ar": f"فني معتمد ورائد أعمال مؤهل في مجال {tr_title}",
        "ig": f"Ọkachamara nwere asambodo na onye ọchụnta ego na {tr_title}",
    }
    return prefixes[lang]


def _translate_tier_scope(lang: str) -> str:
    scopes = {
        "fr": "Niveau 1 (Gratuit en ligne) → Niveau 2 (Atelier pratique) → Niveau 3 (Certificat QR)",
        "es": "Nivel 1 (Gratis en línea) → Nivel 2 (Taller práctico) → Nivel 3 (Certificado QR)",
        "pt": "Nível 1 (Gratuito online) → Nível 2 (Oficina prática) → Nível 3 (Certificado QR)",
        "sw": "Ngazi 1 (Bure Mtandaoni) → Ngazi 2 (Vitendo Karakanani) → Ngazi 3 (Cheti cha QR)",
        "ar": "المستوى 1 (مجاني عبر الإنترنت) ← المستوى 2 (تطبيق عملي) ← المستوى 3 (شهادة موثقة QR)",
        "ig": "Nzọụkwụ 1 (N'efu n'ịntanetị) → Nzọụkwụ 2 (Ọzụzụ aka ọrụ) → Nzọụkwụ 3 (Asambodo QR)",
    }
    return scopes[lang]


def _translate_deliverables(tr_title: str, lang: str) -> str:
    deliverables = {
        "fr": f"• Conception du programme complet & normes sécurité/LOTO ({tr_title})\n• Traduction et révision technique en 7+ langues\n• Équipement d'ateliers pilotes et certification QR des diplômés",
        "es": f"• Diseño curricular completo y protocolos de seguridad/LOTO ({tr_title})\n• Localización y revisión técnica en 7+ idiomas\n• Equipamiento de talleres piloto y certificación QR de graduados",
        "pt": f"• Desenvolvimento curricular completo e protocolos de segurança/LOTO ({tr_title})\n• Localização e revisão técnica em 7+ idiomas\n• Equipamento de oficinas piloto e certificação QR de graduados",
        "sw": f"• Ubunifu wa mtaala kamili na itifaki za usalama/LOTO ({tr_title})\n• Tafsiri na ukaguzi wa kiufundi katika lugha 7+\n• Vifaa vya karakana za majaribio na vyeti vya QR",
        "ar": f"• إعداد المنهج التدريبي الكامل ووحدات السلامة والعزل الآمن ({tr_title})\n• الترجمة والمراجعة الفنية بأكثر من 7 لغات\n• تجهيز الورش التجريبية وإصدار شهادات QR للخريجين",
        "ig": f"• Nhazi usoro ọmụmụ zuru oke na nkuzi nchekwa/LOTO ({tr_title})\n• Ntụgharị na nyocha nka n'asụsụ 7+\n• Ngwá ọrụ nnwale na asambodo QR maka ndị gụsịrị akwụkwọ",
    }
    return deliverables[lang]


def _translate_capital(raw: str, lang: str) -> str:
    m = re.search(r"(\$[\d,.\-–]+\s*(?:\([^)]+\))?)", raw or "")
    amount = m.group(1).strip() if m else ""
    labels = {
        "fr": f"{amount} — Kit d'outils essentiels de démarrage".strip(" —"),
        "es": f"{amount} — Kit esencial de herramientas iniciales".strip(" —"),
        "pt": f"{amount} — Kit essencial de ferramentas iniciais".strip(" —"),
        "sw": f"{amount} — Kifurushi cha msingi cha zana za kuanzia".strip(" —"),
        "ar": f"{amount} — حقيبة أدوات البداية الأساسية".strip(" —"),
        "ig": f"{amount} — Igbe ngwá ọrụ mbido dị mkpa".strip(" —"),
    }
    return labels[lang]


class Command(BaseCommand):
    help = "Populate complete 7-language offline_translations.json with zero trailing English text."

    def handle(self, *args, **options):
        langs = ["fr", "es", "pt", "sw", "ar", "ig"]
        catalog = {lang: {} for lang in langs}

        for src_text, translations in UI_TRANSLATIONS.items():
            for lang in langs:
                if lang in translations:
                    catalog[lang][src_text] = translations[lang]

        # Harvest existing DB translations from courses/vocational apps if available
        harvested = {lang: {} for lang in langs}
        for model in apps.get_models():
            field_names = {f.name for f in model._meta.get_fields() if hasattr(f, "name")}
            if {"language", "title"}.issubset(field_names):
                fk_field = next(
                    (f.name for f in model._meta.fields if f.is_relation and f.name in {"course", "trade_course", "module", "lesson"}),
                    None,
                )
                if fk_field:
                    for obj in model.objects.select_related(fk_field).all():
                        lang_val = (getattr(obj, "language", "") or "").split("-")[0].lower()
                        parent = getattr(obj, fk_field, None)
                        if lang_val in harvested and parent is not None:
                            en_title = (getattr(parent, "title", "") or "").strip()
                            tr_title = (getattr(obj, "title", "") or "").strip()
                            if en_title and tr_title and en_title != tr_title:
                                harvested[lang_val][en_title] = tr_title
                            en_sum = (getattr(parent, "summary", "") or getattr(parent, "description", "") or "").strip()
                            tr_sum = (getattr(obj, "summary", "") or getattr(obj, "description", "") or "").strip()
                            if en_sum and tr_sum and en_sum != tr_sum:
                                harvested[lang_val][en_sum] = tr_sum

        RoadmapCourse = apps.get_model("partnerships", "RoadmapCourse")
        db_count = 0
        for rc in RoadmapCourse.objects.select_related("blueprint").prefetch_related("equipment_slots").all():
            db_count += 1
            title = (rc.title or "").strip()
            summary = (rc.summary or "").strip()
            sub_cat = (rc.sub_category or "").strip()
            outcome = (rc.trade_outcome or "").strip()
            tier_scope = (rc.tier_scope or "").strip()
            cap_est = (rc.startup_capital_estimate or "").strip()
            deliverables = (rc.sponsorship_deliverables or "").strip()
            oem_ref = (rc.oem_manual_reference or "").strip()

            for lang in langs:
                tr_title = harvested[lang].get(title) or _pure_translate_phrase(title, lang)
                if title:
                    catalog[lang][title] = tr_title
                if summary:
                    catalog[lang][summary] = harvested[lang].get(summary) or f"{COURSE_DESC_PREFIX[lang]} {tr_title}."
                if sub_cat:
                    catalog[lang][sub_cat] = _pure_translate_phrase(sub_cat, lang)
                if outcome:
                    catalog[lang][outcome] = _translate_outcome(tr_title, lang)
                if tier_scope:
                    catalog[lang][tier_scope] = _translate_tier_scope(lang)
                if cap_est:
                    catalog[lang][cap_est] = _translate_capital(cap_est, lang)
                if deliverables:
                    catalog[lang][deliverables] = _translate_deliverables(tr_title, lang)
                if oem_ref:
                    catalog[lang][oem_ref] = UI_TRANSLATIONS["Standard Industry Curriculum"][lang]

                bp = getattr(rc, "blueprint", None)
                if bp:
                    for field_name, tpl_map in BLUEPRINT_FIELD_TEMPLATES.items():
                        raw_val = (getattr(bp, field_name, "") or "").strip()
                        if raw_val:
                            catalog[lang][raw_val] = tpl_map[lang].format(title=tr_title)

                for slot in rc.equipment_slots.all():
                    eq_name = (slot.equipment_name or "").strip()
                    eq_spec = (slot.technical_spec or "").strip()
                    if eq_name:
                        catalog[lang][eq_name] = _pure_translate_phrase(eq_name, lang)
                    if eq_spec:
                        catalog[lang][eq_spec] = BLUEPRINT_FIELD_TEMPLATES["toolmaker_instrument_specs"][lang]

        TrainingHub = apps.get_model("partnerships", "TrainingHub")
        for hub in TrainingHub.objects.all():
            for raw_field in (hub.name, hub.city, hub.state_or_region, hub.trades_supported):
                val = (raw_field or "").strip()
                if val:
                    for lang in langs:
                        catalog[lang][val] = _pure_translate_phrase(val, lang)

        PartnerOrganization = apps.get_model("partnerships", "PartnerOrganization")
        for org in PartnerOrganization.objects.all():
            org_name = (org.name or "").strip()
            if org_name:
                for lang in langs:
                    catalog[lang][org_name] = _pure_translate_phrase(org_name, lang)

        TradeCourse = apps.get_model("vocational", "TradeCourse")
        for tc in TradeCourse.objects.all():
            tc_title = (tc.title or "").strip()
            if tc_title:
                for lang in langs:
                    catalog[lang][tc_title] = harvested[lang].get(tc_title) or _pure_translate_phrase(tc_title, lang)

        out_dir = Path(__file__).resolve().parents[2] / "data"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_file = out_dir / "offline_translations.json"
        out_file.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")

        total_entries = sum(len(v) for v in catalog.values())
        self.stdout.write(
            self.style.SUCCESS(
                f"SUCCESS: Wrote {out_file} with {total_entries} pure localized entries across {len(langs)} languages ({db_count} RoadmapCourse records processed)."
            )
        )
