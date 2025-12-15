from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view 
from rest_framework.response import Response 
from rest_framework import status 
from rest_framework.views import APIView

from .models import Gender, Profession, Univer,  Teacher, Student 
from .serialzers import UniverSerialazer, TeacherSerialazer, StudentSerialzer 

# this is for univer
@api_view(['GET'])
def getuniverApi(request): 
	univer = Univer.objects.all()
	ser = UniverSerialazer(univer, many=True)
	return Response(ser.data, status=200)

@api_view(['GET'])
def detailUniverViewApi(request, slug):
	univer = get_object_or_404(Univer, slug = slug)
	
	return Response({
		"id": univer.id,
		"name": univer.name, 
		"slug": univer.slug
	})

@api_view(['POST']) 	
def createUniverApi(request): 
	serilazer = UniverSerialazer(data = request.data)
	if serilazer.is_valid():
		serilazer.save()
		return Response(serilazer.data, status=200) 
	return Response(serilazer.errors)


@api_view(['PUT', 'PATCh']) 
def updateUniverApi(request, pk): 

	univer = get_object_or_404(Univer, pk = pk)
	seriazler = UniverSerialazer(data = request.data, instance  = True, partial = True) 

	if seriazler.is_valid():
		name = seriazler.validated_data.get('name')
		slug = seriazler.validated_data.get('slug')

		univer.name =  name
		univer.slug = slug 

		univer.save() 
		return Response({"Message": "Updated"}, status=status.HTTP_200_OK)
	return Response(seriazler.errors)

@api_view(['DELETE'])
def deleteUniverApi(request):
	univer = Univer.objects.all()
	univer.delete() 
	return Response({"Message": "deleted"})
# end of Univer

# the Begggining of Stundent api
class StudentGetApi(APIView):
	def get(self, request):
		student = Student.objects.all()
		serialzer= StudentSerialzer(student, many= True) 
		return Response(serialzer.data)
	
	def post(self, request):
		student = Student.objects.all()
		ser = StudentSerialzer(data  = request.data,)
		if ser.is_valid():
			ser.save()
			return Response(ser.data)
		return Response(ser.error_messages)


class StudentDetailUpdateDelete(APIView):
	def get_object(self, request, pk): 
		return  get_object_or_404(Student, pk=pk)
	
	def get(self, request, pk):
		student = get_object_or_404(Student, pk =pk)
		seriazler = StudentSerialzer(student)
		return Response(seriazler.data) 

	def put(self,request, pk):
		student = get_object_or_404(Student, pk = pk)
		serialzer = StudentSerialzer(student,data=request.data,  instance = student, partial = True) 
		if serialzer.is_valid():
			serialzer.save()
			return Response(serialzer.data) 
		return Response(serialzer.errors)
	
	def delete(self, request, pk):
		student = get_object_or_404(Student, pk = pk)
		student.delete()
		return Response({"Message": "Deleted"}, status=200) 


# end of students
# Teachers section 
class TeachersgetApi(APIView):
	def get(self, request):
		teacher = Teacher.objects.all()
		serialzer= TeacherSerialazer(teacher, many= True) 
		return Response(serialzer.data)
	
	def post(self, request):
		teacher = Student.objects.all()
		ser = TeacherSerialazer(data  = request.data,)
		if ser.is_valid():
			ser.save()
			return Response(ser.data)
		return Response(ser.error_messages)


class TeacherDetailUpdateDelete(APIView):
	def get_object(self, request, pk): 
		return  get_object_or_404(Teacher, pk=pk)
	
	def get(self, request, pk):
		techer = get_object_or_404(Teacher, pk = pk )
		seriazler = TeacherSerialazer(techer)
		return Response(seriazler.data) 

	def put(self,request, pk):
		techer = get_object_or_404(techer, pk = pk)
		serialzer = TeacherSerialazer(techer,data=request.data,  instance = techer, partial = True) 
		if serialzer.is_valid():
			serialzer.save()
			return Response(serialzer.data) 
		return Response(serialzer.errors)
	
	def delete(self, request, pk):
		techer = self.get_object(pk)
		techer.delete()
		return Response({"Message": "Deleted"}, status=200) 

# end of teachers section