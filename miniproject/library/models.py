from django.db import models

# Create your models here.
class lib(models.Model):
    username=models.CharField(max_length=10)
    password=models.CharField(max_length=10)
    
    #CATEGORY nwme,
    #cover type name
class category(models.Model):
    categoryname=models.CharField(max_length=20)
    def __str__(self):
        return self.categoryname

class cover(models.Model):
    ctype=models.CharField(max_length=20)
    def __str__(self):
        return self.ctype
    
class book(models.Model):
    name=models.CharField(max_length=20)
    author=models.CharField(max_length=20)
    cover_pic=models.FileField(upload_to='media')
    num_of_cpy=models.IntegerField()
    co_id=models.ForeignKey(cover,on_delete=models.CASCADE)
    ca_id=models.ForeignKey(category,on_delete=models.CASCADE)