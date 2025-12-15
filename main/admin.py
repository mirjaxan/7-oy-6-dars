from django.contrib import admin

from .models import Profession, Univer,  Teacher, Student 

admin.site.register(Profession)

@admin.register(Univer)
class UniverAdmin(admin.ModelAdmin):
	list_display =  ('name',)
	prepopulated_fields = {"slug":('name',)}


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
	list_display = ['name', 'profession']
	list_display_links = ['name']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin): 
	list_display = ('name', 'course')