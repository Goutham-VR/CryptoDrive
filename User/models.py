from django.db import models
from Guest.models import *

class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=30,null=True)
    complaint_content=models.CharField(max_length=30)
    complaint_date=models.DateField(auto_now_add=True)
    complaint_status=models.IntegerField(default=0)
    complaint_replay=models.CharField(max_length=30)
    user_id=models.ForeignKey(tbl_user,on_delete=models.CASCADE)

class tbl_feedback(models.Model):
    feedback_content=models.CharField(max_length=30)

class tbl_encryptiondata(models.Model):
    encryptiondata_file=models.CharField(max_length=30,null=True)  
    encryptiondata_text=models.CharField(max_length=30,null=True)  
    encryptiondata_date=models.CharField(max_length=30,null=True)
    encryptiondata_status=models.IntegerField(default=0)
    user_id=models.ForeignKey(tbl_user,on_delete=models.CASCADE)    

class tbl_encryptionfile(models.Model):
    encryptionfile_file = models.FileField(upload_to="encrypted_files/", null=True, blank=True)
    decrypted_file = models.FileField(upload_to="decrypted_files/", null=True, blank=True)  # new
    encryptionfile_date = models.DateTimeField(auto_now_add=True)
    encryptionfile_status=models.IntegerField(default=0)
    user = models.ForeignKey(tbl_user, on_delete=models.CASCADE)
