from django.db import models

# Create your models here.
class tbl_register(models.Model):
    name = models.CharField(max_length=100,default='')
    email = models.EmailField(max_length=100,default='')
    phn = models.CharField(max_length=100,default='')
    pswd = models.CharField(max_length=100,default='')
    uname = models.CharField(max_length=100,default='')
    adrs = models.TextField(default='')
    utype = models.CharField(max_length=100,default='')
    status = models.CharField(max_length=100,default='')
    

class tbl_incident(models.Model):
    user_id = models.ForeignKey(tbl_register, on_delete=models.CASCADE,blank=True, null=True,related_name='incident')
    incidentimage=models.ImageField(upload_to='file',default='null.jpeg')
    incidentvideo=models.ImageField(upload_to='file',default='null.jpeg')
    location=models.CharField(max_length=100,default='')
    plc=models.CharField(max_length=100,default='')
    date=models.CharField(max_length=100,default='')
    time=models.CharField(max_length=100,default='')
    status=models.CharField(max_length=100,default='')
    incident_status=models.CharField(max_length=100,default='')
    case_id=models.CharField(max_length=100,default='')
    description=models.TextField(default='')
    ai_category=models.CharField(max_length=100,default='')
    ai_confidence=models.FloatField(default=0.0)
    police_id = models.ForeignKey(tbl_register, on_delete=models.CASCADE,blank=True, null=True)


class tbl_case(models.Model):
    user_id = models.ForeignKey(tbl_register, on_delete=models.CASCADE,blank=True, null=True,related_name='case')
    police_id = models.ForeignKey(tbl_register, on_delete=models.CASCADE,blank=True, null=True)
    incident_id = models.ForeignKey(tbl_incident, on_delete=models.CASCADE,blank=True, null=True)
    status=models.CharField(max_length=100,default='')
    report = models.TextField(default='')


class tbl_hospital(models.Model):
    name = models.CharField(max_length=100,default='')
    phn = models.CharField(max_length=100,default='')
    adrs = models.TextField(default='')
    pincode = models.CharField(max_length=100,default='')
    description = models.TextField(default='')
    hours = models.TextField(default='')



class tbl_information(models.Model):
    police_id = models.ForeignKey(tbl_register, on_delete=models.CASCADE,blank=True, null=True)
    hospital_id= models.ForeignKey(tbl_hospital, on_delete=models.CASCADE,blank=True, null=True)
    time=models.CharField(max_length=100,default='')
    date=models.CharField(max_length=100,default='')
    adrs=models.TextField(default='')
    description=models.TextField(default='')
    status=models.CharField(max_length=100,default='')
    info_status=models.CharField(max_length=100,default='')
    case_number=models.CharField(max_length=100,default='')
    

class tbl_report(models.Model):
    information_id=models.ForeignKey(tbl_information, on_delete=models.CASCADE,blank=True, null=True)
    police_id=models.ForeignKey(tbl_register, on_delete=models.CASCADE,blank=True, null=True)
    report=models.TextField(default='')
    status=models.CharField(max_length=100,default='')
   
    

    
class tbl_feedback(models.Model):
    user_id=models.ForeignKey(tbl_register, on_delete=models.CASCADE,blank=True, null=True,related_name='user')
    police_id=models.ForeignKey(tbl_register, on_delete=models.CASCADE,blank=True, null=True)
    report=models.TextField(default='')
