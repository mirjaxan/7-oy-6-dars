from rest_framework import serializers
from rest_framework.validators import ValidationError

from .models import Gender, Profession, Univer,  Teacher, Student 

class UniverSerialazer(serializers.Serializer):
	name = serializers.CharField(max_length = 200)
	slug  = serializers.SlugField(max_length = 200)
	is_active = serializers.BooleanField(read_only = True)

	def validate_name(self, title):
		if not title:
			raise ValidationError("Name is required")
		if not title.istitle():
			raise ValidationError("Name must be with Capital letters") 
		
		if len(title) < 3:
			raise ValidationError("Name must be more then 3 digits")
		
		return title
	
	def create(self, validated_data):
		unver = Univer.objects.create(**validated_data)
		return unver
	
	def update(self, instance, validated_data):
		instance['name'] = validated_data.get('name', instance['name']) 
		instance['slug'] = validated_data.get('slug', instance.slug)
		instance['is_active'] = validated_data.get('is_active', instance['is_active'])
		return instance


class TeacherSerialazer(serializers.Serializer):
	name = serializers.CharField(max_length = 200) 
	phone = serializers.IntegerField()
	gender = serializers.CharField(max_length = 200) 
	univer  = serializers.CharField(max_length = 200) 
	profession = serializers.CharField(max_length = 200)

	def validate_name(self, name:str):
		if not name:
			raise ValidationError("Name is required")
		if not name.istitle():
			raise ValidationError("Name must be with Capital letters") 
		
		if len(name) < 3:
			raise ValidationError("Name must be more then 3 digits")
		
		return name
		
	def validate_phone(self, phone):
		if not phone:
			raise ValidationError('Phone number is required') 
		if not str(phone).statswith("+998") and len(phone) != 13:
			raise ValidationError('Phone number is wrong!')
		return phone 
	
	def create(self, validated_data):
		return Teacher.objects.create(**validated_data)

	def update(self, instance, validated_data):
		instance['name'] = validated_data.get('name', instance['name'])
		instance['phone'] = validated_data.get('phone', instance['phone'])
		instance['gender'] = validated_data.get('gender', instance['gender'])
		instance['univer'] = validated_data.get('univer', instance['univer'])
		instance['profession'] = validated_data.get('profession', instance['profession'])
		return super().update(instance, validated_data)


class StudentSerialzer(serializers.ModelSerializer):
	class Meta: 
		model = Student
		fields = ['name', 'phone','univer', 'course', 'is_active'] 

	def to_representation(self, instance):
		data =  super().to_representation(instance)
		data['univer'] = UniverSerialazer(instance.univer).data
		return data 
	
	def validate_course(self, course): 
		courses = [1,2,3,4,5,6]
		if not course:
			raise ValidationError('Course is required!')
		if not str(course).isdigit():
			raise ValidationError("Course must be numbers only!")
		if course not in courses:
			raise ValidationError("Course must be in 1 to 6!") 
		return course
	

		
