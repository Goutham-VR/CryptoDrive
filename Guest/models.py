from django.db import models
from Admin.models import *
class tbl_user(models.Model):
    user_name=models.CharField(max_length=30)
    user_email=models.CharField(max_length=30)
    user_contact=models.CharField(max_length=30)
    user_address=models.CharField(max_length=30)
    user_password=models.CharField(max_length=30)
    user_photo=models.FileField(upload_to="Assets/User/")
    user_proof=models.CharField(max_length=30)
    user_status=models.IntegerField(default=0)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)



