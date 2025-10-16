from django.db import models
from library.models import book
# Create your models here.
#name age gender pfp addres username password
class register(models.Model):
    name=models.CharField(max_length=10)
    age=models.IntegerField()
    gender=models.CharField(max_length=5)
    pfp=models.FileField(upload_to='media')
    address=models.TextField()
    username=models.CharField(max_length=10)
    password=models.CharField(max_length=15)
    
#book id,stud_id,boking date,return date,status(cha(default=pending))
class bookings(models.Model):
    book_id=models.ForeignKey('library.book',on_delete=models.CASCADE)
    student_id=models.ForeignKey(register,on_delete=models.CASCADE)
    booking_date=models.CharField(max_length=12)
    return_date=models.CharField(max_length=12)
    status=models.CharField(default='Pending')