from django.contrib import admin
from .models import ContactInquiry, RealEstateOffering, Service

admin.site.site_header = 'JKG5S Construction & Real Estate Admin'
admin.site.site_title = 'JKG5S Admin Portal'
admin.site.index_title = 'Manage Services, Real Estate Offerings & Client Inquiries'


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('number_label', 'name', 'slug', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'short_description')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(RealEstateOffering)
class RealEstateOfferingAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'location_scope', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('title', 'description', 'location_scope')


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = (
        'reference_code',
        'full_name',
        'phone',
        'project_location',
        'selected_services_list',
        'preferred_contact',
        'status',
        'created_at',
    )
    list_filter = ('status', 'preferred_contact', 'services', 'created_at')
    list_editable = ('status',)
    search_fields = ('reference_code', 'full_name', 'phone', 'email', 'project_location', 'message')
    readonly_fields = ('reference_code', 'created_at', 'updated_at')
    filter_horizontal = ('services',)
    date_hierarchy = 'created_at'

    @admin.display(description='Selected Services')
    def selected_services_list(self, obj):
        return ', '.join(s.name for s in obj.services.all()) or '—'
