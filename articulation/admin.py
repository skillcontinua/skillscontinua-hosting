# C:\hosting\skillscontinua_hosting\articulation\admin.py
from django.contrib import admin
from .models import ArticulationCourse, ArticulationModule, ArticulationLesson


class ArticulationModuleInline(admin.TabularInline):
    model = ArticulationModule
    extra = 1
    fields = ("order", "tier", "title", "summary")


class ArticulationLessonInline(admin.TabularInline):
    model = ArticulationLesson
    extra = 1
    fields = ("order", "title", "estimated_minutes", "is_free_preview")


@admin.register(ArticulationCourse)
class ArticulationCourseAdmin(admin.ModelAdmin):
    list_display = ("title", "track", "tier", "level", "duration_hours", "is_free_tier", "is_featured")
    list_filter = ("track", "tier", "level", "is_free_tier", "is_featured")
    search_fields = ("title", "description", "communication_focus")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ArticulationModuleInline]


@admin.register(ArticulationModule)
class ArticulationModuleAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "tier", "order")
    list_filter = ("tier", "course")
    search_fields = ("title", "summary")
    inlines = [ArticulationLessonInline]


@admin.register(ArticulationLesson)
class ArticulationLessonAdmin(admin.ModelAdmin):
    list_display = ("title", "module", "order", "estimated_minutes", "is_free_preview")
    list_filter = ("is_free_preview", "module__tier", "module__course")
    search_fields = ("title", "core_explanation", "speaking_exercise")