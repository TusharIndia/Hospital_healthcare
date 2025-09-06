from django.contrib import admin
from .models import Doctor, PatientDoctorMapping

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'email', 'phone', 'experience_years', 'consultation_fee', 'created_by')
    list_filter = ('specialization', 'experience_years', 'created_at')
    search_fields = ('name', 'email', 'specialization')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'email', 'phone', 'address')
        }),
        ('Professional Information', {
            'fields': ('specialization', 'qualification', 'experience_years', 'consultation_fee')
        }),
        ('Availability', {
            'fields': ('available_from', 'available_to')
        }),
        ('System Information', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(PatientDoctorMapping)
class PatientDoctorMappingAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'assigned_date', 'created_by')
    list_filter = ('assigned_date', 'doctor__specialization')
    search_fields = ('patient__name', 'doctor__name')
    readonly_fields = ('assigned_date',)
    
    fieldsets = (
        ('Mapping Information', {
            'fields': ('patient', 'doctor', 'notes')
        }),
        ('System Information', {
            'fields': ('assigned_date', 'created_by'),
            'classes': ('collapse',)
        }),
    )
