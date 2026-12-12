from django.core.management.base import BaseCommand
from django.db import transaction
from vocational.models import TradeCourse
from pedagogy.models import PedagogicCourse
from andragogy.models import AndragogicCourse
from heutagogy.models import HeutagogicCourse
from cybergogy.models import CybergogicCourse
from articulation.models import ArticulationCourse

COURSE_TRANSLATIONS = {
    # CYBERGOGY
    "cybergogy-card-1-digital-core": {
        "ar": ("البطاقة 1: معمارية الويب، الأنظمة السحابية، Git والتحقق من الذكاء الاصطناعي",
               "أتقن الميكانيكا الأساسية للأنظمة الرقمية الحديثة: معمارية HTTP/DNS والسحابة، وتدفقات عمل Git القابلة للتكرار، والتحقق المنضبط من الذكاء الاصطناعي.",
               "سطر الأوامر، Git، محرر الأكواد، متصفح الويب، بيئة Python/Cloud"),
        "fr": ("Carte 1 : Architecture Web, Systèmes Cloud, Git et Vérification IA",
               "Maîtrisez les mécanismes fondamentaux des systèmes numériques modernes : architecture HTTP/DNS/cloud, flux Git reproductibles et vérification IA rigoureuse.",
               "Terminal CLI, Git, Éditeur de code, Navigateur Web, Environnement Python/Cloud"),
        "es": ("Tarjeta 1: Arquitectura Web, Sistemas en la Nube, Git y Verificación de IA",
               "Domina la mecánica fundamental de los sistemas digitales modernos: arquitectura HTTP/DNS/nube, flujos Git reproducibles y verificación disciplinada de IA.",
               "Terminal CLI, Git, Editor de código, Navegador Web, Entorno Python/Nube"),
        "pt": ("Cartão 1: Arquitetura Web, Sistemas em Nuvem, Git e Verificação de IA",
               "Domine a mecânica fundamental dos sistemas digitais modernos: arquitetura HTTP/DNS/nuvem, fluxos Git reproduzíveis e verificação disciplinada de IA.",
               "Terminal CLI, Git, Editor de código, Navegador Web, Ambiente Python/Nuvem"),
        "sw": ("Kadi ya 1: Usanifu wa Wavuti, Mifumo ya Wingu, Git na Uhakiki wa AI",
               "Jifunze misingi ya mifumo ya kisasa ya kidijitali: usanifu wa HTTP/DNS/wingu, mtiririko wa kazi wa Git, na uhakiki makini wa AI.",
               "Kiolesura cha CLI, Git, Kihariri cha Msimbo, Kivinjari, Mazingira ya Python/Wingu"),
        "ig": ("Kaadị 1: Nhazi Weebụ, Sistemụ Igwe Ojii, Git na Nnyocha AI",
               "Mụta usoro ntọala nke sistemụ dijitalụ ọgbara ọhụrụ: nhazi HTTP/DNS/igwe ojii, usoro ọrụ Git, na nnyocha AI ziri ezi.",
               "Ngwaọrụ CLI, Git, Ngwa Ide Koodu, Ihe Nchọgharị Weebụ, Python/Cloud"),
    },
    "cybergogy-card-2-fullstack": {
        "ar": ("البطاقة 2: نمذجة البيانات الشاملة، واجهات API والتوطين متعدد اللغات",
               "صمّم منصات ويب قابلة للتوسع ومعتمدة على البيانات: معماريات عامة متعددة المستأجرين، وتكامل واجهات REST API، وتدويل سلس بـ 7 لغات.",
               "Python، Django، PostgreSQL، عميل REST API، ملفات الترجمة PO/MO"),
        "fr": ("Carte 2 : Modélisation Full-Stack, APIs et Localisation Multilingue",
               "Concevez des plateformes web évolutives et pilotées par les données : architectures génériques, intégrations API REST et internationalisation fluide en 7 langues.",
               "Python, Django, PostgreSQL, Client API REST, Fichiers de localisation PO/MO"),
        "es": ("Tarjeta 2: Modelado de Datos Full-Stack, APIs y Localización Multilingüe",
               "Diseña plataformas web escalables basadas en datos: arquitecturas genéricas, integraciones de API REST e internacionalización fluida en 7 idiomas.",
               "Python, Django, PostgreSQL, Cliente API REST, Archivos de localización PO/MO"),
        "pt": ("Cartão 2: Modelagem de Dados Full-Stack, APIs e Localização Multilíngue",
               "Projete plataformas web escaláveis orientadas a dados: arquiteturas genéricas, integrações de API REST e internacionalização fluida em 7 idiomas.",
               "Python, Django, PostgreSQL, Cliente API REST, Arquivos de localização PO/MO"),
        "sw": ("Kadi ya 2: Uundaji wa Data wa Full-Stack, API na Tafsiri ya Lugha Nyingi",
               "Unda majukwaa ya wavuti yanayokua kwa urahisi: miundo jumuishi ya data, muunganisho wa REST API, na tafsiri ya lugha 7.",
               "Python, Django, PostgreSQL, Mteja wa REST API, Faili za Lugha za PO/MO"),
        "ig": ("Kaadị 2: Nhazi Data Full-Stack, API na Ntụgharị Asụsụ Dị Iche Iche",
               "Wuo ikpo okwu weebụ na-agbasa ngwa ngwa: nhazi data zuru oke, njikọ REST API, na ntụgharị asụsụ 7 n'ụzọ dị mfe.",
               "Python, Django, PostgreSQL, Ngwa REST API, Faịlụ Asụsụ PO/MO"),
    },
    # PEDAGOGY
    "pedagogy-card-1-foundations": {
        "ar": ("البطاقة 1: السقالات المعرفية، التسلسل الدقيق والوضوح التعليمي",
               "أتقن كيفية تشفير الدماغ البشري للمعرفة الجديدة: إدارة الحمل المعرفي، والتسلسل الدقيق للخطوات، والترميز البصري المزدوج، والشرح الخالي من المصطلحات المعقدة.",
               "مخططات توضيحية ثنائية الترميز، بطاقات تسلسل الخطوات، مؤقت الحصة"),
        "fr": ("Carte 1 : Échafaudage Cognitif, Micro-Séquençage et Clarté",
               "Maîtrisez la façon dont le cerveau encode les nouvelles connaissances : gestion de la charge cognitive, micro-séquençage, double codage visuel et explication sans jargon.",
               "Diagrammes visuels, Fiches de micro-séquençage, Minuteur pédagogique"),
        "es": ("Tarjeta 1: Andamiaje Cognitivo, Microsecuenciación y Claridad",
               "Domina cómo el cerebro codifica nuevos conocimientos: gestión de la carga cognitiva, microsecuenciación, codificación visual dual y explicación sin jerga.",
               "Diagramas visuales, Fichas de microsecuenciación, Temporizador de clase"),
        "pt": ("Cartão 1: Andaime Cognitivo, Microssequenciamento e Clareza",
               "Domine como o cérebro codifica novos conhecimentos: gestão da carga cognitiva, microssequenciamento, codificação visual dupla e explicação sem jargões.",
               "Diagramas visuais, Fichas de microssequenciamento, Cronômetro de aula"),
        "sw": ("Kadi ya 1: Msingi wa Utambuzi, Mpangilio Mdogo wa Hatua na Uwazi",
               "Jifunze jinsi ubongo unavyopokea maarifa mapya: kudhibiti mzigo wa akili, kupanga hatua ndogo ndogo, michoro ya kuona, na maelezo rahisi.",
               "Michoro ya Kufundishia, Kadi za Hatua Ndogo, Kipima Muda cha Somo"),
        "ig": ("Kaadị 1: Nkwado Nghọta, Nhazi Nzọụkwụ Nta na Nkọwa Doro Anya",
               "Mụta otu ụbụrụ mmadụ si echekwa ihe ọmụma ọhụrụ: njikwa ibu nghọta, nhazi nzọụkwụ nta nta, eserese nkọwa, na nkọwa dị mfe nghọta.",
               "Eserese Nkọwa, Kaadị Nzọụkwụ Nta, Elekere Oge Nkuzi"),
    },
    "pedagogy-card-2-engagement": {
        "ar": ("البطاقة 2: التيسير النشط، الاستقصاء السقراطي وتصحيح الأخطاء",
               "حوّل المتعلمين السلبيين إلى باحثين نشطين عن الحلول من خلال الأسئلة السقراطية، والأمان النفسي، والتغذية الراجعة التشخيصية الفورية.",
               "بنك الأسئلة السقراطية، سجل رصد الأخطاء، بطاقات التقييم التكويني"),
        "fr": ("Carte 2 : Facilitation Active, Questionnement Socratique et Correction d'Erreurs",
               "Transformez des apprenants passifs en acteurs autonomes grâce au questionnement socratique, à la sécurité psychologique et au retour diagnostique en temps réel.",
               "Grille de questions socratiques, Journal de diagnostic, Fiches formatives"),
        "es": ("Tarjeta 2: Facilitación Activa, Indagación Socrática y Corrección de Errores",
               "Transforma audiencias pasivas en solucionadores activos mediante preguntas socráticas, seguridad psicológica y retroalimentación diagnóstica en tiempo real.",
               "Banco de preguntas socráticas, Registro de errores, Fichas formativas"),
        "pt": ("Cartão 2: Facilitação Ativa, Questionamento Socrático e Correção de Erros",
               "Transforme alunos passivos em solucionadores ativos por meio de perguntas socráticas, segurança psicológica e feedback diagnóstico em tempo real.",
               "Banco de perguntas socráticas, Registro de erros, Fichas formativas"),
        "sw": ("Kadi ya 2: Uwezeshaji Hai, Maswali ya Kudadisi na Kusahihisha Makosa",
               "Badilisha wanafunzi wasikilizaji kuwa watatuzi hai wa matatizo kupitia maswali ya kudadisi, mazingira salama, na mrejesho wa haraka.",
               "Mwongozo wa Maswali ya Kudadisi, Daftari la Makosa, Kadi za Tathmini"),
        "ig": ("Kaadị 2: Ndụmọdụ Nkuzi Dị Irè, Ajụjụ Nchọpụta na Ndozi Njehie",
               "Gbanwee ndị na-ege ntị nkịtị ka ha bụrụ ndị na-achọpụta ngwọta site n'ajụjụ nchọpụta, nchekwa uche, na nzaghachi nnyocha ozugbo.",
               "Ndepụta Ajụjụ Nchọpụta, Akwụkwọ Ndekọ Njehie, Kaadị Nnyocha"),
    },
    # ANDRAGOGY
    "andragogy-card-1-adult-roi": {
        "ar": ("البطاقة 1: نقل مهارات الكبار، العائد السريع واكتشاف السوق",
               "مصمم للبالغين المشغولين: حوّل خبراتك الحياتية الحالية إلى مهارات مدرة للدخل بسرعة من خلال التنفيذ القائم على حل المشكلات والتحقق الفعلي من السوق.",
               "مصفوفة التحقق من السوق، دفتر خطة الـ 30 يوماً، قائمة مقابلات العملاء"),
        "fr": ("Carte 1 : Transfert de Compétences Adultes, ROI Rapide et Découverte de Marché",
               "Conçu pour les adultes actifs : convertissez votre expérience en compétences génératrices de revenus grâce à l'exécution pratique et la validation réelle du marché.",
               "Matrice de validation marché, Plan d'action 30 jours, Guide d'entretien client"),
        "es": ("Tarjeta 1: Transferencia de Habilidades para Adultos, ROI Rápido y Descubrimiento de Mercado",
               "Diseñado para adultos ocupados: convierte tu experiencia previa en habilidades rentables mediante ejecución centrada en problemas y validación real de mercado.",
               "Matriz de validación de mercado, Plan de 30 días, Guía de entrevistas"),
        "pt": ("Cartão 1: Transferência de Habilidades para Adultos, ROI Rápido e Descoberta de Mercado",
               "Criado para adultos ocupados: converta sua experiência atual em habilidades geradoras de renda por meio de execução prática e validação real de mercado.",
               "Matriz de validação de mercado, Plano de 30 dias, Roteiro de entrevistas"),
        "sw": ("Kadi ya 1: Uhamishaji wa Ujuzi wa Watu Wazima, Faida ya Haraka na Utafiti wa Soko",
               "Imejengwa kwa watu wazima wenye shughuli nyingi: badilisha uzoefu wako kuwa ujuzi wa kuingiza kipato haraka kupitia uthibitisho halisi wa soko.",
               "Jedwali la Utafiti wa Soko, Mpango wa Siku 30, Mwongozo wa Mahojiano"),
        "ig": ("Kaadị 1: Nnyefe Nkà Ndị Okenye, Uru Ngwa Ngwa na Nchọpụta Ahịa",
               "Emebere ya maka ndị okenye nwere ọrụ: gbanwee ahụmịhe ndụ gị ka ọ bụrụ nkà na-eweta ego ngwa ngwa site n'ịrụ ọrụ bara uru na nyocha ahịa.",
               "Tebụl Nyocha Ahịa, Atụmatụ Ụbọchị 30, Ndepụta Ajụjụ Ndị Ahịa"),
    },
    "andragogy-card-2-venture-ops": {
        "ar": ("البطاقة 2: اقتصاديات الوحدة، استراتيجية التسعير وضبط التدفق النقدي",
               "احمِ هوامش ربحك وحافظ على ملاءة مشروعك: أتقن اقتصاديات الوحدة الحقيقية، والتسعير القائم على القيمة، وانضباط رأس المال العامل، ومسك الدفاتر المالية.",
               "دفتر الصندوق اليومي، حاسبة تكلفة الوحدة، نموذج عرض السعر من 3 خيارات"),
        "fr": ("Carte 2 : Économie Unitaire, Stratégie de Prix et Contrôle de Trésorerie",
               "Protégez vos marges et assurez la solvabilité de votre activité : maîtrisez l'économie unitaire, la tarification par la valeur et la tenue de livres comptables.",
               "Livre de caisse quotidien, Calculateur de coût unitaire, Modèle de devis"),
        "es": ("Tarjeta 2: Economía Unitaria, Estrategia de Precios y Control de Flujo de Caja",
               "Protege tus márgenes y mantén solvente tu negocio: domina la economía unitaria, precios basados en valor, capital de trabajo y registros financieros.",
               "Libro de caja diario, Calculadora de costo unitario, Plantilla de cotización"),
        "pt": ("Cartão 2: Economia Unitária, Estratégia de Preços e Controle de Fluxo de Caixa",
               "Proteja suas margens e mantenha seu negócio solvente: domine a economia unitária, precificação baseada em valor, capital de giro e registros financeiros.",
               "Livro caixa diário, Calculadora de custo unitário, Modelo de orçamento"),
        "sw": ("Kadi ya 2: Uchumi wa Kitengo, Mkakati wa Bei na Udhibiti wa Mtiririko wa Fedha",
               "Linda faida yako na uweke biashara yako imara: jifunze gharama halisi ya kitengo, upangaji wa bei wenye thamani, na utunzaji wa kumbukumbu za fedha.",
               "Daftari la Fedha la Kila Siku, Kikokotoo cha Gharama, Kiolezo cha Bei"),
        "ig": ("Kaadị 2: Akụ na Ụba Otu Ngalaba, Atụmatụ Ọnụahịa na Njikwa Ego",
               "Chebe uru gị ma mee ka azụmahịa gị kwụsie ike: mụta ịgbakọ ọnụahịa ziri ezi, atụmatụ ọnụahịa bara uru, na idekọ ego na-abata na nke na-apụ.",
               "Akwụkwọ Ndekọ Ego Kwa Ụbọchị, Ngwa Mgbakọ Ọnụahịa, Ndepụta Ọnụahịa"),
    },
    # HEUTAGOGY
    "heutagogy-card-1-self-direction": {
        "ar": ("البطاقة 1: الاستقصاء من المبادئ الأولى والتأمل مزدوج الحلقة",
               "انتقل من مجرد اتباع التعليمات إلى إتقان كيفية التعلم: صمّم عقود التعلم الشخصية، وحلّل المشكلات إلى مبادئها الأولى، وراجع نماذجك الذهنية.",
               "عقد التعلم الشخصي، دفتر تحليل المبادئ الأولى، سجل المراجعة الذاتية"),
        "fr": ("Carte 1 : Analyse par Premiers Principes et Réflexion en Double Boucle",
               "Dépassez la simple exécution pour maîtriser votre apprentissage : concevez des contrats d'apprentissage, décomposez les problèmes aux premiers principes et auditez vos modèles.",
               "Contrat d'apprentissage personnel, Carnet des premiers principes, Journal réflexif"),
        "es": ("Tarjeta 1: Indagación desde Primeros Principios y Reflexión de Doble Bucle",
               "Ve más allá de seguir instrucciones y domina cómo aprendes: diseña contratos personales de aprendizaje, reduce problemas a primeros principios y audita tus modelos.",
               "Contrato personal de aprendizaje, Cuaderno de primeros principios, Bitácora"),
        "pt": ("Cartão 1: Investigação por Primeiros Princípios e Reflexão de Ciclo Duplo",
               "Vá além de seguir instruções e domine como você aprende: crie contratos pessoais de aprendizagem, reduza problemas aos primeiros princípios e audite seus modelos.",
               "Contrato pessoal de aprendizagem, Caderno de primeiros princípios, Diário"),
        "sw": ("Kadi ya 1: Uchunguzi wa Misingi ya Awali na Tafakari ya Kina",
               "Vuka hatua ya kufuata maelekezo tu na umudu jinsi unavyojifunza: buni mikataba binafsi ya kujifunza, chambua matatizo hadi misingi yake, na kagua mbinu zako.",
               "Mkataba Binafsi wa Kujifunza, Daftari la Misingi ya Awali, Kumbukumbu"),
        "ig": ("Kaadị 1: Nnyocha Site na Ntọala Mbụ na Ntụgharị Uche Mirị Emi",
               "Gafee naanị isochi ntụziaka wee mụta otu i si amụta ihe: hazie nkwekọrịta mmụta onwe gị, tụlee nsogbu site na ntọala mbụ, ma nyochaa echiche gị.",
               "Nkwekọrịta Mmụta Onwe Onye, Akwụkwọ Nnyocha Ntọala Mbụ, Ndekọ Uche"),
    },
    "heutagogy-card-2-synthesis": {
        "ar": ("البطاقة 2: تقييم الأدلة الأولية وتوليف المعرفة",
               "تجاوز الضوضاء والمعلومات المضللة: قيّم الأدلة الأولية، واكتشف التحيزات الإحصائية والمعرفية، وركّب مستودعات معرفية متينة.",
               "قائمة تدقيق الأدلة الأولية، مستودع الملاحظات البحثية، مصفوفة التحقق"),
        "fr": ("Carte 2 : Évaluation des Preuves Primaires et Synthèse des Connaissances",
               "Écartez le bruit et la désinformation : évaluez les preuves primaires, détectez les biais statistiques et cognitifs, et synthétisez des référentiels durables.",
               "Grille d'évaluation des preuves, Référentiel de notes, Matrice de vérification"),
        "es": ("Tarjeta 2: Evaluación de Evidencia Primaria y Síntesis del Conocimiento",
               "Supera el ruido y la desinformación: evalúa evidencia primaria, detecta sesgos estadísticos y cognitivos, y sintetiza repositorios de conocimiento duraderos.",
               "Lista de verificación de evidencia, Repositorio de notas, Matriz de análisis"),
        "pt": ("Cartão 2: Avaliação de Evidências Primárias e Síntese do Conhecimento",
               "Supere o ruído e a desinformação: avalie evidências primárias, detecte vieses estatísticos e cognitivos e sintetize repositórios duradouros de conhecimento.",
               "Checklist de evidências primárias, Repositório de notas, Matriz de análise"),
        "sw": ("Kadi ya 2: Tathmini ya Ushahidi wa Msingi na Uunganishaji wa Maarifa",
               "Epuka upotoshaji na kelele za habari: tathmini ushahidi wa msingi, gundua upendeleo wa takwimu, na uunde hazina imara ya maarifa.",
               "Orodha ya Uhakiki wa Ushahidi, Hazina ya Kumbukumbu, Jedwali la Uchambuzi"),
        "ig": ("Kaadị 2: Nnyocha Ihe Akaebe Mbụ na Nchịkọta Ihe Ọmụma",
               "Wepụ mkpọtụ na ozi ụgha: nyochaa ihe akaebe mbụ, chọpụta nhụsianya ndekọ ọnụọgụgụ, ma chịkọta ebe nchekwa ihe ọmụma siri ike.",
               "Ndepụta Nnyocha Akaebe, Ebe Nchekwa Ihe Ọmụma, Tebụl Nnyocha"),
    },
    # ARTICULATION
    "articulation-foundation-clarity": {
        "ar": ("النطق السليم والحديث الواضح — المستوى الأول: الأساس الشامل (الدروس 1–9)",
               "ابنِ وضوحاً صوتياً راسخاً من الأساس: دعم التنفس الحجابي، ونطق الحروف الساكنة بدقة، وإبراز حروف العلة، وإيقاع المقاطع الصوتية.",
               "مسجل صوت الهاتف، مرآة للتدريب، مؤقت زمني، ودفتر تمارين صوتية"),
        "fr": ("Articulation & Élocution Claire — Niveau 1 : Fondation Universelle",
               "Construisez une clarté vocale inébranlable : soutien respiratoire diaphragmatique, consonnes nettes, voyelles ouvertes et rythme syllabique.",
               "Enregistreur vocal mobile, Miroir d'entraînement, Minuteur, Carnet vocal"),
        "es": ("Articulación y Habla Clara — Nivel 1: Fundamento Universal",
               "Construye una claridad vocal sólida desde la base: respiración diafragmática, consonantes nítidas, proyección de vocales y ritmo silábico.",
               "Grabadora de voz móvil, Espejo de práctica, Temporizador, Cuaderno vocal"),
        "pt": ("Articulação e Fala Clara — Nível 1: Fundação Universal",
               "Construa clareza vocal sólida desde a base: respiração diafragmática, consoantes nítidas, projeção de vogais e ritmo silábico.",
               "Gravador de voz no celular, Espelho de treino, Cronômetro, Caderno vocal"),
        "sw": ("Matamshi Bora na Uongeaji Wazi — Ngazi ya 1: Msingi wa Jumla",
               "Jenga uwazi thabiti wa sauti kuanzia mwanzo: kupumua kwa kiwambo cha kifua, konsonanti safi, irabu wazi, na mpangilio wa silabi.",
               "Kinasa Sauti cha Simu, Kioo cha Mazoezi, Kipima Muda, Daftari la Sauti"),
        "ig": ("Nkwupụta Okwu Doro Anya — Ọkwa 1: Ntọala Zuru Oke",
               "Wuo olu doro anya site na ntọala: nkwado iku ume, mkpụrụokwu doro anya, ụdaume mepere emepe, na usoro ụda okwu.",
               "Igwe Ndekọ Olu Ekwentị, Envo Nlegharị Anya, Elekere Oge, Akwụkwọ Olu"),
    },
    "articulation-professional-workplace": {
        "ar": ("الإتقان المهني وفي بيئة العمل — المستوى الثالث: القيادة التطبيقية (الدروس 19–27)",
               "قد اجتماعات عمل عالية الثقة، واشرح المفاهيم التقنية لأصحاب المصلحة، وهدّئ العملاء المنزعجين، واعرض أسعارك بثقة ودون تردد.",
               "مسجل صوت الهاتف، بطاقة العرض الفني من 3 أجزاء، مؤقت زمني"),
        "fr": ("Maîtrise Professionnelle & Milieu de Travail — Niveau 3 : Autorité Appliquée",
               "Dirigez des réunions professionnelles inspirant confiance, traduisez des concepts techniques, apaisez les clients difficiles et annoncez vos tarifs avec assurance.",
               "Enregistreur vocal, Fiche de devis en 3 parties, Minuteur, Carnet vocal"),
        "es": ("Maestría Profesional y Laboral — Nivel 3: Autoridad Aplicada",
               "Lidera reuniones laborales de alta confianza, traduce conceptos técnicos para clientes, calma situaciones difíciles y presenta precios con seguridad.",
               "Grabadora de voz, Ficha de cotización en 3 partes, Temporizador, Cuaderno"),
        "pt": ("Maestria Profissional e no Trabalho — Nível 3: Autoridade Aplicada",
               "Conduza reuniões profissionais de alta confiança, traduza conceitos técnicos para clientes, acalme situações tensas e apresente preços com segurança.",
               "Gravador de voz, Ficha de orçamento em 3 partes, Cronômetro, Caderno"),
        "sw": ("Umahiri wa Kitaaluma na Kazini — Ngazi ya 3: Mamlaka ya Vitendo",
               "Ongoza vikao vya kazi vyenye kuaminika, fafanua masuala ya kiufundi kwa wateja, tuliza wateja waliokasirika, na taja bei kwa kujiamini.",
               "Kinasa Sauti, Kadi ya Bei ya Sehemu 3, Kipima Muda, Daftari la Kazi"),
        "ig": ("Ịka Nkà n'Ọrụ na Ebe Ọrụ — Ọkwa 3: Nduzi Bara Uru",
               "Duzie nzukọ ọrụ nwere ntụkwasị obi, kọwaa okwu teknụzụ n'ụzọ dị mfe maka ndị ahịa, mee ka ndị ahịa were iwe dajụọ, ma kwuo ọnụahịa gị n'atụghị egwu.",
               "Igwe Ndekọ Olu, Kaadị Ọnụahịa Akụkụ 3, Elekere Oge, Akwụkwọ Ọrụ"),
    },
}

VOCATIONAL_SLUG_TRANSLATIONS = {
    "workstation-server-hardware-tier-1-foundation": {
        "ar": ("أجهزة محطات العمل والخوادم — المستوى 1: سلامة التفريغ الكهروستاتيكي ومعمارية ATX وفحص مزود الطاقة",
               "أتقن سلامة التفريغ الكهروستاتيكي (ESD) على طاولة العمل، والأنظمة الفرعية للوحات الأم ATX/E-ATX، ومعمارية المعالج والذاكرة، واختبار خطوط مزود الطاقة بالملتيميتر.",
               "سوار معصم وحصيرة ESD، طقم مفكات مغناطيسية دقيقة، ملتيميتر رقمي CAT III، فاحص مزود الطاقة 24-Pin، معجون حراري وكحول IPA 99%"),
        "ig": ("Ngwaọrụ Kọmputa Ọrụ na Seva — Ọkwa 1: Nchekwa ESD, Nhazi ATX na Nnyocha PSU",
               "Mụta nchekwa ọkụ eletrik ESD n'elu tebụl ọrụ, akụkụ bọọdụ ATX/E-ATX, nhazi CPU/RAM, na iji multimeter nyochaa ike PSU.",
               "Mgbaaka na Ute ESD, Setịpụ Skrudraiva Dị Mkpa, Multimeter Dijitalụ, Ngwa Nnyocha PSU 24-Pin, Manu Jụrụ Oyi na IPA 99%"),
        "fr": ("Stations de Travail & Serveurs — Niveau 1 : Sécurité ESD, Architecture ATX et Diagnostic PSU",
               "Maîtrisez la sécurité ESD sur établi, les sous-systèmes de cartes mères ATX/E-ATX, l'architecture CPU/RAM et le test des rails d'alimentation au multimètre.",
               "Bracelet et tapis antistatique ESD, Jeu de tournevis de précision, Multimètre numérique, Testeur PSU 24 broches, Pâte thermique et alcool IPA 99%"),
        "es": ("Estaciones de Trabajo y Servidores — Nivel 1: Seguridad ESD, Arquitectura ATX y Diagnóstico de PSU",
               "Domina la seguridad electrostática (ESD) en banco, subsistemas de placas base ATX/E-ATX, arquitectura CPU/RAM y pruebas de rieles de fuente con multímetro.",
               "Pulsera y tapete antiestático ESD, Juego de destornilladores de precisión, Multímetro digital, Probador PSU de 24 pines, Pasta térmica y alcohol IPA 99%"),
        "pt": ("Estações de Trabalho e Servidores — Nível 1: Segurança ESD, Arquitetura ATX e Diagnóstico de PSU",
               "Domine a segurança eletrostática (ESD) em bancada, subsistemas de placas-mãe ATX/E-ATX, arquitetura CPU/RAM e testes de trilhos de fonte com multímetro.",
               "Pulseira e manta antiestática ESD, Kit de chaves de precisão, Multímetro digital, Testador PSU 24 pinos, Pasta térmica e álcool IPA 99%"),
        "sw": ("Kompyuta za Kazi na Seva — Ngazi ya 1: Usalama wa ESD, Usanifu wa ATX na Upimaji wa PSU",
               "Jifunze usalama wa umeme tuli (ESD) mezani, mifumo ya bodi mama za ATX/E-ATX, usanifu wa CPU/RAM, na upimaji wa umeme wa PSU kwa multimeter.",
               "Mkanda na Mkeka wa ESD, Bisibisi za Usahihi, Multimeter ya Kidijitali, Kipima PSU cha Pini 24, Mafuta ya Joto na IPA 99%"),
    },
    "workshop-instructor-tier-1-foundation": {
        "ar": ("منهجية مدربي الورش — المستوى 1: الإشراف على السلامة وعزل الطاقة والعروض التوضيحية",
               "أتقن تقسيم مناطق المخاطر في الورشة، وإجراءات عزل الطاقة (LOTO)، وتطبيق معدات الوقاية الشخصية، ونموذج العرض العملي من 4 مراحل.",
               "قفل وبطاقة عزل الطاقة LOTO، فاحص مقابس RCD/GFCI، كاشف الجهد غير التلامسي، قائمة فحص طفايات الحريق، لوح تدقيق السلامة"),
        "ig": ("Usoro Ndị Nkuzi Ụlọ Ọrụ — Ọkwa 1: Nlekọta Nchekwa, LOTO na Ngosi Nzọụkwụ 4",
               "Mụta ikewa mpaghara ihe ize ndụ n'ụlọ ọrụ, mkpọchi ọkụ LOTO, iji ngwa nchekwa PPE, na usoro ngosi nkà nzọụkwụ 4.",
               "Mkpọchi na Kaadị LOTO, Ngwa Nnyocha Soketị RCD/GFCI, Ngwa Nchọpụta Ọkụ n'Emetụghị Aka, Ndepụta Nnyocha Ngwa Mgbanyụ Ọkụ"),
        "fr": ("Méthodologie des Formateurs d'Atelier — Niveau 1 : Supervision Sécurité, LOTO et Démonstrations en 4 Étapes",
               "Maîtrisez le zonage des risques en atelier, la consignation LOTO, le port des EPI et le modèle de démonstration pratique en 4 étapes.",
               "Cadenas et étiquette LOTO, Testeur de prise RCD/GFCI, Détecteur de tension sans contact, Checklist extincteur, Grille d'audit sécurité"),
        "es": ("Metodología de Instructores de Taller — Nivel 1: Supervisión de Seguridad, LOTO y Demostraciones en 4 Etapas",
               "Domina la zonificación de riesgos en taller, bloqueo/etiquetado (LOTO), control de EPP y el modelo de demostración práctica en 4 etapas.",
               "Candado y etiqueta LOTO, Probador de enchufes RCD/GFCI, Detector de voltaje sin contacto, Checklist de extintores, Tabla de auditoría"),
        "pt": ("Metodologia de Instrutores de Oficina — Nível 1: Supervisão de Segurança, LOTO e Demonstrações em 4 Etapas",
               "Domine o zoneamento de riscos na oficina, bloqueio/etiquetagem (LOTO), uso de EPIs e o modelo de demonstração prática em 4 etapas.",
               "Cadeado e etiqueta LOTO, Testador de tomada RCD/GFCI, Detector de tensão sem contato, Checklist de extintor, Prancheta de auditoria"),
        "sw": ("Mbinu za Wakufunzi wa Karakana — Ngazi ya 1: Usimamizi wa Usalama, LOTO na Maonyesho ya Hatua 4",
               "Jifunze mgawanyo wa maeneo hatarishi karakanani, kufunga umeme (LOTO), matumizi ya vifaa vya kujikinga (PPE), na mfumo wa maonyesho wa hatua 4.",
               "Kufuli na Lebo ya LOTO, Kipima Soketi cha RCD/GFCI, Kigunduzi cha Volti bila Kugusa, Orodha ya Kizima Moto, Ubao wa Ukaguzi"),
    },
    "beauty-grooming-tier-1-foundation": {
        "ar": ("الحلاقة وتصفيف الشعر والمكياج وفن الأظافر — المستوى 1: النظافة والتعقيم واستشارة العملاء",
               "مستوى مجاني: أتقن نظافة الصالون وتعقيم الأدوات، وفحص سلامة البشرة وفروة الرأس والأظافر، واستشارة العملاء، والعناية بالأدوات.",
               "محلول تعقيم الأدوات، مناشف نظيفة وأشرطة رقبة، قفازات وأدوات أحادية الاستخدام، ماكينات قص وأمشاط ومبارد أظافر، مرآة وقائمة استشارة"),
        "ig": ("Ịkpụ Isi, Mmezi Ntutu, Makeup & Nail Art — Ọkwa 1: Ịdị Ọcha na Ndụmọdụ Ndị Ahịa",
               "ỌKWA N'EFU: Mụta ịdị ọcha nke ụlọ mma na ihicha ngwaọrụ, nnyocha nchekwa akpụkpọ ahụ/isi/mbọ, na ịgwa ndị ahịa okwu nke ọma.",
               "Ọgwụ Mgbukpọ Nje Ngwaọrụ, Akwa Hichaa Ahụ Dị Ọcha, Uwe Aka, Igwe Mkpụ Isi, Mbo na Ngwa Mbọ, Envo na Ndepụta Ajụjụ"),
        "fr": ("Barbier, Coiffure, Maquillage & Nail Art — Niveau 1 : Hygiène et Consultation Client",
               "NIVEAU GRATUIT : Maîtrisez l'hygiène du salon et la désinfection des outils, le contrôle de la peau/cuir chevelu/ongles et la consultation client.",
               "Solution désinfectante type Barbicide, Serviettes propres et bandes de cou, Gants jetables, Tondeuses, peignes et limes, Miroir et fiche client"),
        "es": ("Barbería, Peluquería, Maquillaje y Arte en Uñas — Nivel 1: Higiene y Consulta",
               "NIVEL GRATUITO: Domina la higiene del salón y desinfección de herramientas, revisión de piel/cuero cabelludo/uñas y consulta al cliente.",
               "Solución desinfectante, Toallas limpias y tiras de cuello, Guantes desechables, Máquinas, peines y limas, Espejo y ficha de consulta"),
        "pt": ("Barbearia, Cabeleireiro, Maquiagem e Nail Art — Nível 1: Higiene e Consulta",
               "NÍVEL GRATUITO: Domine a higiene do salão e sanitização de ferramentas, avaliação de pele/couro cabeludo/unhas e consulta ao cliente.",
               "Solução desinfetante, Toalhas limpas e protetores de pescoço, Luvas descartáveis, Máquinas, pentes e lixas, Espelho e ficha de consulta"),
        "sw": ("Unyozi, Ususi wa Nywele, Vipodozi & Kucha — Ngazi ya 1: Usafi na Ushauri kwa Mteja",
               "NGAZI YA BURE: Jifunze usafi wa saluni na kutakasa vifaa, ukaguzi wa usalama wa ngozi/kichwa/kucha, na ushauri wa kitaalamu kwa mteja.",
               "Dawa ya Kutakasa Vifaa, Taulo Safi na Karatasi za Shingo, Glovu za Kutupa, Mashine za Kunyoa, Vitana na Tupa za Kucha, Kioo"),
    },
    "off-grid-solar-tier-1-foundation": {
        "ar": ("أنظمة الطاقة الشمسية والعاكسات المستقلة — المستوى 1: الأساسيات وفحص الموقع",
               "مستوى مجاني: ابنِ ثقة حقيقية في عادات السلامة الكهربائية، وأدوات الفحص الأساسية، وتدقيق الأسطح والظلال، وحساب الأحمال اليومية بالواط/ساعة.",
               "ملتيميتر كماشة رقمي، شريط قياس، بوصلة وتطبيق مسار الشمس، طقم مفكات معزولة، قائمة تدقيق الموقع، أحذية ونظارات سلامة"),
        "ig": ("Sistemụ Ike Anyanwụ na Inverter — Ọkwa 1: Ntọala na Nnyocha Ebe Nrụnye",
               "ỌKWA N'EFU: Wuo ntụkwasị obi na nchekwa ọkụ eletrik, ngwaọrụ dị mkpa, nnyocha elu ụlọ na ndò, na mgbakọ ike eletrik kwa ụbọchị (Wh).",
               "Multimeter Dijitalụ, Tepụ Nlele, Kompasị/Ngwa Anyanwụ, Skrudraiva Ekpuchiri Ekpuchi, Ndepụta Nnyocha, Akpụkpọ Ụkwụ na Envo Nchekwa"),
        "fr": ("Systèmes Solaires Autonomes & Onduleurs — Niveau 1 : Fondation et Audit de Site",
               "NIVEAU GRATUIT : Maîtrisez la sécurité électrique, les outils essentiels de terrain, l'audit d'ombrage de toiture et le calcul quotidien des charges en Wh.",
               "Pince multimètre numérique, Mètre ruban, Boussole/app solaire, Tournevis isolés, Fiche d'audit de site, Chaussures et lunettes de sécurité"),
        "es": ("Sistemas Solares Autónomos e Inversores — Nivel 1: Fundamentos y Auditoría de Sitio",
               "NIVEL GRATUITO: Desarrolla hábitos seguros en electricidad, herramientas de campo, auditoría de sombras en techos y cálculo diario de cargas en Wh.",
               "Pinza amperimétrica digital, Cinta métrica, Brújula/app solar, Destornilladores aislados, Lista de auditoría, Botas y gafas de seguridad"),
        "pt": ("Sistemas Solares Off-Grid e Inversores — Nível 1: Fundação e Auditoria de Local",
               "NÍVEL GRATUITO: Domine hábitos de segurança elétrica, ferramentas de campo, auditoria de sombreamento em telhados e cálculo diário de carga em Wh.",
               "Alicate amperímetro digital, Trena, Bússola/app solar, Chaves isoladas, Checklist de auditoria, Botas e óculos de segurança"),
        "sw": ("Mifumo ya Umeme wa Jua na Vibadilishaji (Inverter) — Ngazi ya 1: Msingi na Ukaguzi wa Eneo",
               "NGAZI YA BURE: Jenga ujasiri katika usalama wa umeme, zana muhimu za kazi, ukaguzi wa paa na vivuli, na hesabu ya matumizi ya umeme ya kila siku (Wh).",
               "Multimeter ya Kubana ya Kidijitali, Futi ya Kupimia, Dira/App ya Jua, Bisibisi Zilizofunikwa, Orodha ya Ukaguzi, Viatu na Miwani ya Usalama"),
    },
}

SOCIAL_TRANSLATIONS = {
    "whatsapp": {
        "ig": "Sonye na Otu Ndị Ọrụ Aka na Ndị Nduzi na WhatsApp",
        "ar": "انضم إلى ملتقى الحرفيين والموجهين على واتساب",
        "fr": "Rejoindre le Hub WhatsApp Métiers & Mentors",
        "es": "Únete al Hub de Oficios y Mentores en WhatsApp",
        "pt": "Entre no Hub de Ofícios e Mentores no WhatsApp",
        "sw": "Jiunge na Kituo cha Mafundi na Washauri WhatsApp",
    },
    "youtube": {
        "ig": "Ụlọ Nnyocha SkillsContinua na YouTube",
        "ar": "مختبر SkillsContinua الميداني على يوتيوب",
        "fr": "Laboratoire Terrain SkillsContinua sur YouTube",
        "es": "Laboratorio de Campo SkillsContinua en YouTube",
        "pt": "Laboratório de Campo SkillsContinua no YouTube",
        "sw": "Maabara ya Vitendo ya SkillsContinua YouTube",
    },
    "telegram": {
        "ig": "Ọwa Ajụjụ na Azịza Ndị Ọkachamara na Telegram",
        "ar": "قناة أسئلة وأجوبة الفنيين على تيليجرام",
        "fr": "Canal Q&R Techniciens sur Telegram",
        "es": "Canal de Preguntas Técnicas en Telegram",
        "pt": "Canal de Perguntas Técnicas no Telegram",
        "sw": "Kituo cha Maswali ya Mafundi Telegram",
    },
    "linkedin": {
        "ig": "Netwọkụ Ndị Gụsịrị Akwụkwọ Nwere Asambodo SkillsContinua",
        "ar": "شبكة خريجي SkillsContinua المعتمدين",
        "fr": "Réseau des Diplômés Certifiés SkillsContinua",
        "es": "Red de Egresados Verificados SkillsContinua",
        "pt": "Rede de Egressos Verificados SkillsContinua",
        "sw": "Mtandao wa Wahitimu Waliothibitishwa SkillsContinua",
    },
}

POST_TRANSLATIONS = {
    "executive-articulation-client-scoping": {
        "ig": ("Nkwupụta Okwu na Nduzi: Otu E Si Ewepụta Ọnụahịa Teknụzụ Ka Ndị Ahịa Kwenye N'egbughị Oge",
               "Dochie ọnụahịa nkịtị na nkọwa akụkụ atọ: Nsogbu, Ọkwa Ndozi Ziri Ezi, na Akwụkwọ Ikike Ọrụ nke na-ewulite ntụkwasị obi ozugbo."),
        "ar": ("النطق والقيادة: صياغة عروض الأسعار الفنية ليوافق عليها العملاء دون مساومة",
               "استبدل الأسعار الإجمالية الغامضة بملخص من 3 أجزاء: المشكلة، ومعيار الجودة، وضمان العمل لبناء ثقة فورية."),
        "fr": ("Articulation & Leadership : Présenter des Devis Techniques Sans Marchandage",
               "Remplacez les prix forfaitaires flous par un dossier en 3 parties : Problème, Norme de Tolérance et Garantie."),
        "es": ("Articulación y Liderazgo: Cómo Presentar Cotizaciones Técnicas Sin Regateos",
               "Reemplaza precios globales vagos con un informe de 3 partes: Problema, Estándar de Tolerancia y Garantía."),
        "pt": ("Articulação e Liderança: Como Apresentar Orçamentos Técnicos Sem Pechincha",
               "Substitua preços fechados vagos por um resumo em 3 partes: Problema, Padrão de Tolerância e Garantia."),
        "sw": ("Matamshi na Uongozi: Kupanga Bei za Kiufundi Ili Wateja Wakubali Bila Ubishi",
               "Badilisha bei zisizoeleweka na maelezo ya sehemu 3: Tatizo, Kiwango cha Ubora, na Dhamana ya Kazi."),
    },
    "commercial-livestock-weekly-fcr-ledger": {
        "ig": ("Akwụkwọ Nduzi Ọrụ Ugbo: Ndekọ Nri Anụmanụ Kwa Izu (FCR) Iji Chebe Uru",
               "Nri anụmanụ na-eri 65–75% nke ego mmepụta. Mụta usoro ịtụ ihe atụ kwa ụbọchị asaa iji chọpụta mgbanwe mmiri ma ọ bụ nri n'oge."),
        "ar": ("دليل الأعمال الزراعية: تتبع معدل التحويل الغذائي الأسبوعي (FCR) لحماية الأرباح",
               "يمثل العلف 65–75% من تكلفة الإنتاج الحيواني. تعلّم بروتوكول الوزن الأسبوعي لاكتشاف أي خلل مبكراً."),
        "fr": ("Guide Agrobusiness : Suivre l'Indice de Consommation Hebdomadaire (FCR) pour Protéger ses Marges",
               "L'alimentation représente 65 à 75 % des coûts d'élevage. Maîtrisez le protocole de pesée sur 7 jours."),
        "es": ("Guía Agroindustrial: Seguimiento Semanal de Conversión Alimenticia (FCR) para Proteger Márgenes",
               "El alimento representa el 65–75% del costo pecuario. Aprende el protocolo semanal de pesaje de muestra."),
        "pt": ("Manual do Agronegócio: Acompanhamento Semanal de Conversão Alimentar (FCR) para Proteger Margens",
               "A ração representa 65–75% do custo pecuário. Aprenda o protocolo semanal de pesagem amostral."),
        "sw": ("Mwongozo wa Kilimo-Biashara: Kufuatilia Uwiano wa Chakula wa Kila Wiki (FCR) Kulinda Faida",
               "Chakula huchukua 65–75% ya gharama za ufugaji. Jifunze utaratibu wa kupima sampuli kila baada ya siku 7."),
    },
    "cat6-pure-copper-vs-cca-poe-cctv-trap": {
        "ig": ("Ọnyà CCTV na Netwọkụ: Ihe Mere Waya CCA Ethernet Ji Eme Ka Igwefoto Kwụsị Ọrụ N'abalị",
               "Igwefoto na-arụ ọrụ n'ehihie ma kwụsị n'elekere 7 nke mgbede mgbe ọkụ infrared gbanyere. Mụta physics nke waya Copper-Clad Aluminium (CCA)."),
        "ar": ("فخ كاميرات المراقبة والشبكات: لماذا يسبب كابل CCA انقطاع الكاميرات ليلاً",
               "تعمل الكاميرات ظهراً وتنقطع الساعة 7 مساءً عند تشغيل إضاءة الأشعة تحت الحمراء. تعرّف على فيزياء مقاومة كابلات CCA."),
        "fr": ("Piège CCTV & Réseau : Pourquoi le Câble Ethernet CCA Coupe les Caméras la Nuit",
               "Les caméras fonctionnent à midi et s'éteignent à 19h lorsque les LED infrarouges s'allument. Comprenez la résistance des câbles CCA."),
        "es": ("Trampa CCTV y Redes: Por Qué el Cable Ethernet CCA Apaga las Cámaras de Noche",
               "Las cámaras funcionan al mediodía y fallan a las 7 PM al encenderse los LED infrarrojos. Conoce la física del cable CCA."),
        "pt": ("Armadilha CCTV e Redes: Por Que o Cabo Ethernet CCA Desliga Câmeras à Noite",
               "As câmeras funcionam ao meio-dia e caem às 19h quando os LEDs infravermelhos ligam. Entenda a resistência do cabo CCA."),
        "sw": ("Mtego wa CCTV na Mtandao: Kwa Nini Waya wa CCA Huzima Kamera Usiku",
               "Kamera hufanya kazi mchana na kuzima saa 1 usiku taa za infrared zinapowaka. Jifunze fizikia ya waya wa CCA."),
    },
}


class Command(BaseCommand):
    help = "Offline-hydrates 7-language fields on featured homepage courses, social channels, and Village posts."

    @transaction.atomic
    def handle(self, *args, **options):
        from village.models import SocialChannel, CommunityPost

        updated = 0
        models = [CybergogicCourse, PedagogicCourse, AndragogicCourse, HeutagogicCourse, ArticulationCourse]

        for Model in models:
            for slug, lang_map in COURSE_TRANSLATIONS.items():
                obj = Model.objects.filter(slug=slug).first()
                if not obj:
                    continue
                for lang, (t_val, d_val, tools_val) in lang_map.items():
                    setattr(obj, f"title_{lang}", t_val)
                    setattr(obj, f"description_{lang}", d_val)
                    if hasattr(obj, f"required_tools_{lang}"):
                        setattr(obj, f"required_tools_{lang}", tools_val)
                obj.save()
                updated += 1

        for slug, lang_map in VOCATIONAL_SLUG_TRANSLATIONS.items():
            obj = TradeCourse.objects.filter(slug=slug).first()
            if not obj:
                continue
            for lang, (t_val, d_val, tools_val) in lang_map.items():
                setattr(obj, f"title_{lang}", t_val)
                setattr(obj, f"description_{lang}", d_val)
                if hasattr(obj, f"required_tools_{lang}"):
                    setattr(obj, f"required_tools_{lang}", tools_val)
            obj.save()
            updated += 1

        for sc in SocialChannel.objects.filter(is_active=True):
            key = (sc.platform or "").lower()
            for k, lang_map in SOCIAL_TRANSLATIONS.items():
                if k in key or k in (sc.handle_or_label or "").lower():
                    for lang, label in lang_map.items():
                        setattr(sc, f"handle_or_label_{lang}", label)
                    sc.save()
                    updated += 1
                    break

        for slug, lang_map in POST_TRANSLATIONS.items():
            post = CommunityPost.objects.filter(slug=slug).first()
            if not post:
                continue
            for lang, (t_val, ex_val) in lang_map.items():
                setattr(post, f"title_{lang}", t_val)
                if hasattr(post, f"excerpt_{lang}"):
                    setattr(post, f"excerpt_{lang}", ex_val)
            post.save()
            updated += 1


        # Hydrate CommunityPost summary fields
        for slug, lang_map in POST_TRANSLATIONS.items():
            post = CommunityPost.objects.filter(slug=slug).first()
            if not post:
                continue
            for lang, (t_val, ex_val) in lang_map.items():
                for fname in ("summary", "excerpt", "content"):
                    if hasattr(post, f"{fname}_{lang}") and fname != "content":
                        setattr(post, f"{fname}_{lang}", ex_val)
            post.save()

        # Hydrate MediaStream, ForumTopic, and MonetizationOffer cards
        from village.models import MediaStream, ForumTopic, MonetizationOffer

        MEDIA_MAP = {
            "60-Second Field Tip": {
                "ig": ("Ndụmọdụ Ọrụ nke Sekọnd 60: Ịkpọchi na Ichebe Njikọ IP67 PoE N'èzí",
                       "Otu eriri mmiri na gland mgbochi mmiri si egbochi nchara n'ime njikọ RJ45."),
                "ar": ("نصيحة ميدانية في 60 ثانية: كبس وعزل موصلات IP67 PoE الخارجية",
                       "كيف تمنع حلقات التنقيط والوصلات المقاومة للماء تآكل الرطوبة داخل موصلات RJ45."),
                "fr": ("Astuce Terrain 60s : Sertissage & Étanchéité des Connecteurs IP67 PoE",
                       "Comment les boucles d'égouttement et presse-étoupes empêchent la corrosion dans les coupleurs RJ45."),
                "es": ("Consejo de Campo 60s: Crimpado y Sellado de Conectores IP67 PoE Exteriores",
                       "Cómo los bucles de goteo y prensacables evitan la corrosión por humedad en conectores RJ45."),
                "pt": ("Dica de Campo 60s: Crimpagem e Vedação de Conectores IP67 PoE Externos",
                       "Como alças de gotejamento e prensa-cabos evitam corrosão por umidade em conectores RJ45."),
                "sw": ("Dokezo la Sekunde 60: Kufunga na Kuzuia Maji Kwenye Viunganishi vya IP67 PoE",
                       "Jinsi mikunjo ya kudondosha maji inavyozuia kutu ndani ya viunganishi vya RJ45."),
            },
            "Workshop Replay": {
                "ig": ("Ndekọ Ọzụzụ: Nhazi Django & Cloud Multi-Language n'elu Lean RAM",
                       "Nkọwa usoro maka nhazi ajụjụ data, mmekọrịta ntụgharị asụsụ na-anọghị n'ịntanetị, na ntinye koodu n'egbughị oge."),
                "ar": ("إعادة ورشة العمل: تصميم منصات Django والسحابة متعددة اللغات بذاكرة محدودة",
                       "شرح معماري لتحسين الاستعلامات ومزامنة الترجمة دون اتصال والنشر دون توقف."),
                "fr": ("Replay Atelier : Concevoir des Plateformes Django Multilingues sur RAM Légère",
                       "Présentation architecturale : optimisation des requêtes, synchro hors-ligne et déploiement sans interruption."),
                "es": ("Repetición Taller: Diseño de Plataformas Django Multilingües en RAM Ligera",
                       "Recorrido de arquitectura sobre optimización de consultas, traducción offline y despliegues sin caídas."),
                "pt": ("Replay Workshop: Criando Plataformas Django Multilíngues em RAM Enxuta",
                       "Visão arquitetural sobre otimização de consultas, tradução offline e deploy sem inatividade."),
                "sw": ("Marudio ya Warsha: Kuunda Majukwaa ya Django ya Lugha Nyingi Kwenye RAM Ndogo",
                       "Mwongozo wa usanifu kuhusu kuboresha data, tafsiri ya nje ya mtandao, na usambazaji bila kusimama."),
            },
            "Low-Data Field Podcast": {
                "ig": ("Pọdkastị Data Dị Ala: Njehie 7 Dị Oké Ọnụ na Nrụnye Hybrid Solar & LiFePO4",
                       "Nkọwa olu banyere waya nkwukọrịta BMS, nha DC breaker, na nchekwa ụwa (earthing)."),
                "ar": ("بودكاست ميداني منخفض البيانات: 7 أخطاء مكلفة في أنظمة الطاقة الشمسية الهجينة و LiFePO4",
                       "تحليل صوتي لكابلات اتصال BMS وتحديد قواطع التيار المستمر والتأريض الوقائي."),
                "fr": ("Podcast Terrain Faible Débit : 7 Erreurs Coûteuses en Solaire Hybride & LiFePO4",
                       "Analyse audio des câbles BMS, du dimensionnement des disjoncteurs DC et de la mise à la terre."),
                "es": ("Podcast de Campo Bajo Consumo: 7 Errores Costosos en Solar Híbrido y LiFePO4",
                       "Análisis en audio sobre cables BMS, dimensionamiento de breakers DC y puesta a tierra."),
                "pt": ("Podcast de Campo Baixo Dados: 7 Erros Caros em Solar Híbrido e LiFePO4",
                       "Análise em áudio sobre cabos BMS, dimensionamento de disjuntores DC e aterramento."),
                "sw": ("Podikasti ya Data Ndogo: Makosa 7 ya Gharama Kwenye Mifumo ya Solar & LiFePO4",
                       "Uchambuzi wa sauti kuhusu nyaya za BMS, ukubwa wa DC breaker, na uwekaji wa waya wa ardhini."),
            },
        }
        for m in MediaStream.objects.filter(is_featured=True):
            for prefix, lang_map in MEDIA_MAP.items():
                if prefix.lower() in (m.title or "").lower():
                    for lang, (t_val, s_val) in lang_map.items():
                        setattr(m, f"title_{lang}", t_val)
                        for mfield in ("summary", "description", "caption"):
                            if hasattr(m, f"{mfield}_{lang}"):
                                setattr(m, f"{mfield}_{lang}", s_val)
                    m.save()
                    break

        FORUM_MAP = {
            "Welcome to The Village Mentor Q&A": {
                "ig": ("Nnọọ na Ajụjụ & Azịza Ndị Nduzi Obodo Nta — Otu E Si Ezipụta Nlele Ọrụ Maka Azịza Ngwa Ngwa",
                       "Nnọọ n'ebe nzukọ ndị ọrụ na ndị nduzi SkillsContinua! Mgbe ị na-ajụ ajụjụ nnyocha, tinye ụdị ngwaọrụ na nlele ọkụ."),
                "ar": ("مرحباً بكم في منتدى أسئلة الموجهين — كيفية نشر القراءات الميدانية للحصول على إجابات سريعة",
                       "مرحباً بكم في ملتقى موجهي SkillsContinua! عند طرح سؤال تشخيصي، اذكر طراز الجهاز والقراءات المقاسة."),
                "fr": ("Bienvenue sur le Forum Q&R des Mentors — Comment Publier vos Relevés Terrain",
                       "Bienvenue sur le hub des mentors SkillsContinua ! Indiquez le modèle de l'équipement et vos mesures."),
                "es": ("Bienvenido al Foro Q&R de Mentores — Cómo Publicar Lecturas de Campo",
                       "¡Bienvenido al centro de mentores de SkillsContinua! Incluye el modelo del equipo y tus mediciones."),
                "pt": ("Bem-vindo ao Fórum Q&R de Mentores — Como Postar Leituras de Campo",
                       "Bem-vindo ao hub de mentores SkillsContinua! Inclua o modelo do equipamento e suas medições."),
                "sw": ("Karibu Kwenye Jukwaa la Washauri — Jinsi ya Kutuma Vipimo vya Kazi kwa Majibu ya Haraka",
                       "Karibu kwenye kituo cha washauri wa SkillsContinua! Taja aina ya kifaa na vipimo ulivyopata."),
            },
            "M.2 NVMe SSD": {
                "ig": ("M.2 NVMe SSD Anaghị Apụta na UEFI BIOS Mgbe Emechara Heatsink Repaste",
                       "Mgbe e hichara uzuzu ma tinye thermal paste ọhụrụ na laptọọpụ onye ahịa, sistemụ na-abanye ozugbo na BIOS..."),
                "ar": ("قرص M.2 NVMe SSD لا يظهر في UEFI BIOS بعد تجديد المعجون الحراري",
                       "بعد تنظيف الغبار وتجديد المعجون الحراري في حاسوب العميل، يقلع النظام مباشرة إلى إعدادات BIOS..."),
                "fr": ("SSD M.2 NVMe Invisible dans le BIOS UEFI Après Remplacement de Pâte Thermique",
                       "Après le nettoyage de la poussière et le renouvellement de la pâte thermique, le PC démarre directement sur le BIOS..."),
                "es": ("SSD M.2 NVMe No Aparece en UEFI BIOS Tras Cambiar Pasta Térmica",
                       "Después de limpiar el polvo y renovar la pasta térmica en una laptop, el equipo inicia directo en BIOS..."),
                "pt": ("SSD M.2 NVMe Não Aparece na BIOS UEFI Após Troca de Pasta Térmica",
                       "Após limpar a poeira e renovar a pasta térmica em um notebook, o sistema inicia direto na BIOS..."),
                "sw": ("M.2 NVMe SSD Haionekani Kwenye UEFI BIOS Baada ya Kubadilisha Thermal Paste",
                       "Baada ya kusafisha vumbi na kuweka thermal paste mpya kwenye laptop, kompyuta inawaka moja kwa moja hadi BIOS..."),
            },
            "Setting Inverter Low-Voltage": {
                "ig": ("Nhazi Inverter Low-Voltage Cutoff N'elu Ọkwa Nchekwa LiFePO4 BMS",
                       "Ọ bụrụ na batrị 48V LiFePO4 BMS agbanyụọ n'ihi obere voltaji n'abalị, inverter na-akwụsị kpamkpam..."),
                "ar": ("ضبط فصل الجهد المنخفض للعاكس فوق عتبة حماية بطارية LiFePO4 BMS",
                       "إذا فصل نظام حماية بطارية LiFePO4 بجهد 48 فولت أثناء أحمال الليل، يتوقف العاكس بالكامل..."),
                "fr": ("Régler la Coupure Basse Tension de l'Onduleur au-dessus du Seuil BMS LiFePO4",
                       "Si le BMS d'une batterie LiFePO4 48V coupe en sous-tension la nuit, l'onduleur s'arrête complètement..."),
                "es": ("Ajustar el Corte por Bajo Voltaje del Inversor Sobre el Umbral BMS LiFePO4",
                       "Si el BMS de una batería LiFePO4 de 48V se desconecta por bajo voltaje de noche, el inversor se apaga..."),
                "pt": ("Ajustar o Corte de Baixa Tensão do Inversor Acima do Limite BMS LiFePO4",
                       "Se o BMS de uma bateria LiFePO4 48V desarmar por baixa tensão à noite, o inversor desliga totalmente..."),
                "sw": ("Kuweka Kiwango cha Chini cha Volti ya Inverter Juu ya Kizingiti cha LiFePO4 BMS",
                       "Ikiwa betri ya 48V LiFePO4 BMS itazima kutokana na volti ndogo usiku, inverter huzima kabisa..."),
            },
        }
        for ft in ForumTopic.objects.all():
            for prefix, lang_map in FORUM_MAP.items():
                if prefix.lower() in (ft.title or "").lower():
                    for lang, (t_val, b_val) in lang_map.items():
                        setattr(ft, f"title_{lang}", t_val)
                        if hasattr(ft, f"body_{lang}"):
                            setattr(ft, f"body_{lang}", b_val)
                    ft.save()
                    break

        OFFER_MAP = {
            "Tier 1": {
                "ig": ("Ọkwa 1 — Ntọala na Nkwadebe Ọrụ", "Nweta N'efu",
                       "Nweta akwụkwọ ntụziaka ntọala, ụkpụrụ nchekwa, eserese teknụzụ SVG, na nkuzi olu gafee ngalaba ọrụ na agụmakwụkwọ niile."),
                "ar": ("المستوى 1 — التأسيس والجاهزية العملية", "وصول مجاني",
                       "احصل على الأدلة التأسيسية وبروتوكولات السلامة والمخططات الفنية SVG والملخصات الصوتية عبر جميع الركائز."),
                "fr": ("Niveau 1 — Fondation & Préparation d'Atelier", "Accès Gratuit",
                       "Accédez aux manuels de base, protocoles de sécurité, schémas techniques SVG et briefings audio sur tous les piliers."),
                "es": ("Nivel 1 — Fundamentos y Preparación Práctica", "Acceso Gratuito",
                       "Accede a manuales básicos, protocolos de seguridad, esquemas técnicos SVG y resúmenes de audio en todos los pilares."),
                "pt": ("Nível 1 — Fundação e Prontidão Prática", "Acesso Gratuito",
                       "Acesse manuais básicos, protocolos de segurança, esquemas técnicos SVG e áudios em todos os pilares."),
                "sw": ("Ngazi ya 1 — Msingi na Utayari wa Kazi", "Ufikiaji wa Bure",
                       "Pata miongozo ya msingi, taratibu za usalama, michoro ya kiufundi ya SVG, na mafunzo ya sauti katika nguzo zote."),
            },
            "Tier 2": {
                "ig": ("Ọkwa 2 — Ụzọ Ịka Nkà N'ọrụ", "Nweta Dị Ọnụ Ala",
                       "Mụta nnyocha aka na aka, ịchọpụta nsogbu, ụkpụrụ nrụnye ziri ezi, na omume ọrụ ndị ahịa n'ezie."),
                "ar": ("المستوى 2 — مسار الكفاءة العملية", "وصول ميسّر حسب المستوى",
                       "أتقن التشخيص العملي وعزل الأعطال والمعايير المرجعية المنظمة وتدريبات سير العمل الواقعية مع العملاء."),
                "fr": ("Niveau 2 — Parcours de Compétence Pratique", "Accès Abordable par Niveau",
                       "Maîtrisez le diagnostic pratique, l'isolation des pannes, les normes de référence et les exercices clients réels."),
                "es": ("Nivel 2 — Ruta de Competencia Práctica", "Acceso Asequible por Nivel",
                       "Domina el diagnóstico práctico, aislamiento de fallas, estándares de referencia y ejercicios reales con clientes."),
                "pt": ("Nível 2 — Trilha de Proficiência Prática", "Acesso Acessível por Nível",
                       "Domine diagnósticos práticos, isolamento de falhas, padrões de referência e simulações reais com clientes."),
                "sw": ("Ngazi ya 2 — Njia ya Umahiri wa Vitendo", "Ufikiaji wa Gharama Nafuu",
                       "Jifunze uchunguzi wa vitendo, kutambua hitilafu, viwango vya rejea, na mazoezi halisi ya kuhudumia wateja."),
            },
            "Tier 3": {
                "ig": ("Ọkwa 3 — Onye Ọkachamara na Asambodo QR", "Ịka Nkà Zuru Oke + NJ QR",
                       "Nweta asambodo QR nwere nchekwa pụrụ iche na ndekọ ikike nke ndị were mmadụ n'ọrụ, NGO, na ndị ahịa nwere ike ịnwale n'ịntanetị."),
                "ar": ("المستوى 3 — الممارس المحترف وشهادة QR", "إتقان كامل + هوية QR",
                       "احصل على شهادات QR محمية وسجلات كفاءة قابلة للتحقق عبر الإنترنت من قبل أصحاب العمل والمنظمات الدولية."),
                "fr": ("Niveau 3 — Maître Praticien & Certificat QR", "Maîtrise Complète + ID QR",
                       "Obtenez des certificats QR infalsifiables et des relevés de compétences vérifiables en ligne par les employeurs et ONG."),
                "es": ("Nivel 3 — Maestro Practicante y Credencial QR", "Maestría Total + ID QR",
                       "Obtén credenciales QR verificables en línea por empleadores, ONG y clientes comerciales."),
                "pt": ("Nível 3 — Mestre Praticante e Credencial QR", "Maestria Total + ID QR",
                       "Conquiste credenciais QR verificáveis online por empregadores, ONGs e clientes comerciais."),
                "sw": ("Ngazi ya 3 — Mtaalamu Mkuu na Cheti cha QR", "Umahiri Kamili + Kitambulisho cha QR",
                       "Pata vyeti vya QR vinavyoweza kuthibitishwa mtandaoni na waajiri, mashirika ya kimataifa (NGO), na wateja."),
            },
        }
        for off in MonetizationOffer.objects.filter(is_active=True):
            for prefix, lang_map in OFFER_MAP.items():
                if prefix.lower() in (off.title or "").lower():
                    for lang, (t_val, p_val, d_val) in lang_map.items():
                        setattr(off, f"title_{lang}", t_val)
                        for pfield in ("price_label", "price_display", "subtitle", "tagline", "tier_badge"):
                            if hasattr(off, f"{pfield}_{lang}"):
                                setattr(off, f"{pfield}_{lang}", p_val)
                        if hasattr(off, f"description_{lang}"):
                            setattr(off, f"description_{lang}", d_val)
                    off.save()
                    break

        self.stdout.write(self.style.SUCCESS(f"Hydrated 7-language fields for {updated} homepage, social & Village items offline."))
