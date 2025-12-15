from django.urls import path 

from .views import getuniverApi, detailUniverViewApi, createUniverApi, updateUniverApi, deleteUniverApi, StudentGetApi,StudentDetailUpdateDelete, TeachersgetApi, TeacherDetailUpdateDelete

urlpatterns = [
	path("", getuniverApi), 
	path('unvcreate/',createUniverApi),
	path('unv/update/<int:pk>/',updateUniverApi),
	path('delete/unv/<int:pk>/',deleteUniverApi),
	path("univer/<slug:slug>/", detailUniverViewApi),
	path('stds/', StudentGetApi.as_view()),
	path('stds/<int:pk>/', StudentDetailUpdateDelete.as_view()),
	path('tchrs/<int:pk>/', TeacherDetailUpdateDelete.as_view()),
	path('tchr/', TeachersgetApi.as_view()), 
]