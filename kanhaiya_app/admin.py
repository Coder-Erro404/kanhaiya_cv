from django.contrib import admin

from .models import (
    Contact,
    Education,
    Experience,
    Highlight,
    PortfolioProfile,
    SkillCategory,
    addblog,
)


@admin.register(PortfolioProfile)
class PortfolioProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Hero', {
            'fields': ('name', 'role', 'subtitle', 'hero_description', 'profile_image', 'email', 'phone', 'location', 'linkedin_url', 'github_url', 'experience_summary', 'experience_label', 'availability', 'cv_file')
        }),
        ('About', {
            'fields': ('about_heading', 'about_description', 'about_content')
        }),
        ('Section Headings', {
            'fields': ('skills_heading', 'skills_description', 'experience_heading', 'experience_description', 'projects_heading', 'projects_description', 'education_heading', 'contact_heading', 'contact_description', 'website_url')
        }),
    )

    def has_add_permission(self, request):
        return not PortfolioProfile.objects.exists() and super().has_add_permission(request)


@admin.register(Highlight)
class HighlightAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('role', 'company', 'date_range', 'order')
    list_editable = ('order',)


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'institution', 'order')
    list_editable = ('order',)


@admin.register(addblog)
class AddBlogAdmin(admin.ModelAdmin):
    list_display = ('p_name', 'author', 'timeStamp')
    list_filter = ('timeStamp',)
    search_fields = ('p_name', 'author', 'Decri', 'content')
    ordering = ('-timeStamp',)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('F_name', 'L_name', 'email', 'phone', 'timeStamp')
    search_fields = ('F_name', 'L_name', 'email', 'phone')
