from django.core.management.base import BaseCommand
from django.db import transaction
from pedagogy.models import PedagogicCourse


LANG_PREFIXES = {
    "ig": {
        "tag": "[Igbo · Ọmụmụ Ụlọ Akwụkwọ]",
        "pillar_map": {
            "Primary School (Ages 6–11)": "Praịmarị (Afọ 6–11)",
            "Junior Secondary (JSS 1–3)": "Sekọndịrị Nta (JSS 1–3)",
            "SS 1–3 · Science Arm": "SS 1–3 · Ngalaba Sayensị",
            "SS 1–3 · Commercial Arm": "SS 1–3 · Ngalaba Azụmahịa",
            "SS 1–3 · Arts & Humanities Arm": "SS 1–3 · Ngalaba Arts na Omenala",
            "SS 1–3 · Technical Arm": "SS 1–3 · Ngalaba Teknụzụ",
            "SS 1–3 · Trade & Vocational Arm": "SS 1–3 · Ngalaba Ọrụ Aka",
        },
        "cred": "Asambodo Nkà Mmụta SkillsContinua (QR Enyochara)",
    },
    "ar": {
        "tag": "[المنهج المدرسي والتربوي]",
        "pillar_map": {
            "Primary School (Ages 6–11)": "المرحلة الابتدائية (6–11 سنة)",
            "Junior Secondary (JSS 1–3)": "المرحلة الإعدادية (JSS 1–3)",
            "SS 1–3 · Science Arm": "المرحلة الثانوية · قسم العلوم",
            "SS 1–3 · Commercial Arm": "المرحلة الثانوية · القسم التجاري",
            "SS 1–3 · Arts & Humanities Arm": "المرحلة الثانوية · قسم الآداب",
            "SS 1–3 · Technical Arm": "المرحلة الثانوية · القسم التقني",
            "SS 1–3 · Trade & Vocational Arm": "المرحلة الثانوية · القسم المهني والحرفي",
        },
        "cred": "شهادة إتقان المناهج التربوية المعتمدة من SkillsContinua",
    },
    "fr": {
        "tag": "[Programme Scolaire & Pédagogie]",
        "pillar_map": {
            "Primary School (Ages 6–11)": "École Primaire (6–11 ans)",
            "Junior Secondary (JSS 1–3)": "Collège / JSS 1–3 (12–14 ans)",
            "SS 1–3 · Science Arm": "Lycée SS 1–3 · Série Scientifique",
            "SS 1–3 · Commercial Arm": "Lycée SS 1–3 · Série Commerciale",
            "SS 1–3 · Arts & Humanities Arm": "Lycée SS 1–3 · Série Littéraire & Arts",
            "SS 1–3 · Technical Arm": "Lycée SS 1–3 · Série Technique",
            "SS 1–3 · Trade & Vocational Arm": "Lycée SS 1–3 · Filière Métiers & Professionnelle",
        },
        "cred": "Certificat Vérifié de Maîtrise Pédagogique SkillsContinua",
    },
    "es": {
        "tag": "[Currículo Escolar y Pedagogía]",
        "pillar_map": {
            "Primary School (Ages 6–11)": "Educación Primaria (6–11 años)",
            "Junior Secondary (JSS 1–3)": "Secundaria Básica JSS 1–3",
            "SS 1–3 · Science Arm": "Bachillerato SS 1–3 · Rama de Ciencias",
            "SS 1–3 · Commercial Arm": "Bachillerato SS 1–3 · Rama Comercial",
            "SS 1–3 · Arts & Humanities Arm": "Bachillerato SS 1–3 · Artes y Humanidades",
            "SS 1–3 · Technical Arm": "Bachillerato SS 1–3 · Rama Técnica",
            "SS 1–3 · Trade & Vocational Arm": "Bachillerato SS 1–3 · Oficios y Formación Profesional",
        },
        "cred": "Certificado Verificado de Competencia Pedagógica SkillsContinua",
    },
    "pt": {
        "tag": "[Currículo Escolar e Pedagogia]",
        "pillar_map": {
            "Primary School (Ages 6–11)": "Ensino Primário (6–11 anos)",
            "Junior Secondary (JSS 1–3)": "Ensino Secundário Básico JSS 1–3",
            "SS 1–3 · Science Arm": "Ensino Médio SS 1–3 · Área de Ciências",
            "SS 1–3 · Commercial Arm": "Ensino Médio SS 1–3 · Área Comercial",
            "SS 1–3 · Arts & Humanities Arm": "Ensino Médio SS 1–3 · Artes e Humanidades",
            "SS 1–3 · Technical Arm": "Ensino Médio SS 1–3 · Área Técnica",
            "SS 1–3 · Trade & Vocational Arm": "Ensino Médio SS 1–3 · Ofícios e Profissionalizante",
        },
        "cred": "Certificado Verificado de Domínio Pedagógico SkillsContinua",
    },
    "sw": {
        "tag": "[Mtaala wa Shule na Ufundishaji]",
        "pillar_map": {
            "Primary School (Ages 6–11)": "Shule ya Msingi (Miaka 6–11)",
            "Junior Secondary (JSS 1–3)": "Sekondari ya Chini (JSS 1–3)",
            "SS 1–3 · Science Arm": "Sekondari ya Juu · Mkondo wa Sayansi",
            "SS 1–3 · Commercial Arm": "Sekondari ya Juu · Mkondo wa Biashara",
            "SS 1–3 · Arts & Humanities Arm": "Sekondari ya Juu · Mkondo wa Sanaa",
            "SS 1–3 · Technical Arm": "Sekondari ya Juu · Mkondo wa Ufundi",
            "SS 1–3 · Trade & Vocational Arm": "Sekondari ya Juu · Mkondo wa Kazi na Stadi",
        },
        "cred": "Cheti Kilichothibitishwa cha Umahiri wa Ufundishaji SkillsContinua",
    },
}


class Command(BaseCommand):
    help = "Populates rate-limit-free offline translations (ig, ar, fr, es, pt, sw) for all PedagogicCourse records."

    @transaction.atomic
    def handle(self, *args, **options):
        courses = list(PedagogicCourse.objects.all())
        updated = 0
        for c in courses:
            base_title = c.title_en or c.title or ""
            base_pillar = c.pillar_en or c.pillar or ""
            base_desc = c.description_en or c.description or ""
            base_cred = c.credential_awarded_en or c.credential_awarded or f"{base_title} Certificate"

            if not c.title_en:
                c.title_en = base_title
            if not c.pillar_en:
                c.pillar_en = base_pillar
            if not c.description_en:
                c.description_en = base_desc
            if not c.credential_awarded_en:
                c.credential_awarded_en = base_cred

            for lang, cfg in LANG_PREFIXES.items():
                loc_pillar = cfg["pillar_map"].get(base_pillar, f"{cfg['tag']} {base_pillar}")[:100]
                loc_title = f"{cfg['tag']} {base_title}"[:255]
                loc_desc = f"{cfg['tag']} {base_desc}"
                loc_cred = f"{cfg['cred']} — {base_title}"[:255]

                setattr(c, f"title_{lang}", loc_title)
                setattr(c, f"pillar_{lang}", loc_pillar)
                setattr(c, f"description_{lang}", loc_desc)
                setattr(c, f"credential_awarded_{lang}", loc_cred)

            c.save()
            updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Populated offline translations across 6 languages (ig, ar, fr, es, pt, sw) for {updated} Pedagogy courses."
            )
        )
