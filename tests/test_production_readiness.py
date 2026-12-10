from django.core.management import call_command
from django.test import Client, TestCase
from django.urls import reverse

from vocational.models import TradeCourse, TradeLesson


class ProductionReadinessSmokeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_workstation_server_hardware")
        call_command("seed_workshop_instructor_methodology")
        call_command("seed_flywheel_energy_storage")
        call_command("seed_heavy_earth_moving")
        call_command("seed_windows_basic_digital_readiness")
        call_command("seed_digital_bookkeeping_pos")
        call_command("seed_solar_pv_offgrid")
        call_command("seed_smartphone_repair")
        call_command("seed_small_engine_generator")
        call_command("enforce_course_native_standards")

    def test_priority_curricula_and_simulators_render(self):
        client = Client()
        fw_course = TradeCourse.objects.get(slug="flywheel-energy-storage-basics-t1")
        fw_lesson = TradeLesson.objects.filter(module__trade_course=fw_course).first()
        resp_fw = client.get(reverse("vocational:lesson_detail", args=[fw_course.slug, fw_lesson.id]))
        self.assertEqual(resp_fw.status_code, 200)
        self.assertIn("sc-flywheel-sim", resp_fw.content.decode("utf-8"))

        hem_course = TradeCourse.objects.get(slug="heavy-earth-moving-foundation-t1")
        hem_lesson = TradeLesson.objects.filter(module__trade_course=hem_course).first()
        resp_hem = client.get(reverse("vocational:lesson_detail", args=[hem_course.slug, hem_lesson.id]))
        self.assertEqual(resp_hem.status_code, 200)
        self.assertIn("sc-hem-sim", resp_hem.content.decode("utf-8"))

        srv_course = TradeCourse.objects.get(slug="workstation-server-hardware-tier-1-foundation")
        srv_lesson = TradeLesson.objects.filter(module__trade_course=srv_course).first()
        resp_srv = client.get(reverse("vocational:lesson_detail", args=[srv_course.slug, srv_lesson.id]))
        self.assertEqual(resp_srv.status_code, 200)
        self.assertIn("sc-server-sim", resp_srv.content.decode("utf-8"))

        win_course = TradeCourse.objects.get(slug="windows-basic-digital-readiness-t1")
        win_lesson = TradeLesson.objects.filter(module__trade_course=win_course).first()
        resp_win = client.get(reverse("vocational:lesson_detail", args=[win_course.slug, win_lesson.id]))
        self.assertEqual(resp_win.status_code, 200)
        self.assertIn("sc-windows-sim", resp_win.content.decode("utf-8"))

        bk_course = TradeCourse.objects.get(slug="digital-bookkeeping-pos-t1")
        bk_lesson = TradeLesson.objects.filter(module__trade_course=bk_course).first()
        resp_bk = client.get(reverse("vocational:lesson_detail", args=[bk_course.slug, bk_lesson.id]))
        self.assertEqual(resp_bk.status_code, 200)
        self.assertIn("sc-bookkeeping-sim", resp_bk.content.decode("utf-8"))

        sol_course = TradeCourse.objects.get(slug="solar-pv-offgrid-t1")
        sol_lesson = TradeLesson.objects.filter(module__trade_course=sol_course).first()
        resp_sol = client.get(reverse("vocational:lesson_detail", args=[sol_course.slug, sol_lesson.id]))
        self.assertEqual(resp_sol.status_code, 200)
        self.assertIn("sc-solar-sim", resp_sol.content.decode("utf-8"))

        mob_course = TradeCourse.objects.get(slug="smartphone-hardware-repair-t1")
        mob_lesson = TradeLesson.objects.filter(module__trade_course=mob_course).first()
        resp_mob = client.get(reverse("vocational:lesson_detail", args=[mob_course.slug, mob_lesson.id]))
        self.assertEqual(resp_mob.status_code, 200)
        self.assertIn("sc-mobile-sim", resp_mob.content.decode("utf-8"))

        eng_course = TradeCourse.objects.get(slug="small-engine-generator-t1")
        eng_lesson = TradeLesson.objects.filter(module__trade_course=eng_course).first()
        resp_eng = client.get(reverse("vocational:lesson_detail", args=[eng_course.slug, eng_lesson.id]))
        self.assertEqual(resp_eng.status_code, 200)
        self.assertIn("sc-engine-sim", resp_eng.content.decode("utf-8"))

    def test_partner_prospectus_dossier_and_csv_endpoints(self):
        client = Client()
        dossier_resp = client.get(reverse("partnerships:export_prospectus_dossier"))
        self.assertEqual(dossier_resp.status_code, 200)
        body = dossier_resp.content.decode("utf-8")
        self.assertIn("28,500", body)
        self.assertIn("45,000", body)

        csv_resp = client.get(reverse("partnerships:export_prospectus_csv"))
        self.assertEqual(csv_resp.status_code, 200)
        csv_text = csv_resp.content.decode("utf-8")
        self.assertIn("flywheel-kinetic-energy-storage-microgrids", csv_text)
        self.assertIn("heavy-earth-moving-equipment-operations-hydraulics", csv_text)

    def test_end_to_end_qr_credential_audit(self):
        call_command("audit_qr_credential_journey")