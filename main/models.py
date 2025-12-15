from django.db import models
from django.utils.text import slugify

class Gender(models.TextChoices):
	MALE = 'male', 'Male'
	FEMALE = 'female', 'Female'
	
class Profession(models.Model):
	title = models.CharField(max_length=200)
	is_active = models.BooleanField(default=True)

	def __str__(self):
		return self.title

class Univer(models.Model): 
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200)
	is_active = models.BooleanField(default=True) 

	def __str__(self):
		return self.name

	def save(self, *args, **kwargs):
		slug = slugify(self.name)
		count = 1 
		while Univer.objects.filter(slug=slug).exists():
			self.slug = + f"{slug}-{count}"
			count +=1
		return super().save(*args, **kwargs)


class Teacher(models.Model):
	name = models.CharField(max_length=200)
	phone = models.CharField(max_length=200)
	gender = models.CharField(choices=Gender, max_length=200) 
	univer = models.ForeignKey(Univer, on_delete=models.CASCADE)
	profession = models.ForeignKey(Profession, on_delete=models.CASCADE)

	def __str__(self):
		return self.name

class Student(models.Model):
	name = models.CharField(max_length=200) 
	phone = models.CharField(max_length=200) 
	gender = models.CharField(choices=Gender, max_length=200)
	univer = models.ForeignKey(Univer, on_delete=models.CASCADE)
	course = models.PositiveIntegerField(default=1)
	is_active = models.BooleanField(default=True)

	def __str__(self):
		return self.name