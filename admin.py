from django.contrib import admin

from .models import ContactMessage, Education, Experience, Profile, Project, Skill

admin.site.site_header = "Martinho Pereira - Admin Dashboard"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Jere kontéudu website"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("fullname", "profession", "email", "phone")

    def has_add_permission(self, request):
        return not Profile.objects.exists()  # Perfil iha de'it ida


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("school", "degree", "major", "year_from", "year_to")
    list_filter = ("degree",)
    search_fields = ("school", "major")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("skill_name", "skill_group", "proficiency", "sort_no")
    list_filter = ("skill_group",)
    search_fields = ("skill_name",)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "tech_stack", "created")
    search_fields = ("title", "tech_stack")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "date_from", "date_to")
    search_fields = ("organization", "role")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("sender_name", "sender_email", "subject", "seen", "received_at")
    list_filter = ("seen", "received_at")
    search_fields = ("sender_name", "sender_email", "subject", "body")
    readonly_fields = ("sender_name", "sender_email", "subject", "body", "received_at")
    actions = ["mark_seen", "mark_unseen"]

    def has_add_permission(self, request):
        return False

    @admin.action(description="Marka nu'udar lee ona")
    def mark_seen(self, request, queryset):
        queryset.update(seen=True)

    @admin.action(description="Marka nu'udar seidauk lee")
    def mark_unseen(self, request, queryset):
        queryset.update(seen=False)
