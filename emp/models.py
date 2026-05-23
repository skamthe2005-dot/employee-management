from django.db import models

class department(models.Model):
    name = models.CharField(max_length=100,null=False)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Role(models.Model):
    name=models.CharField(max_length=100,null=False)

    def __str__(self):
        return self.name

class employee(models.Model):
    first_name=models.CharField(max_length=100,null=False )
    last_name=models.CharField(max_length=100)
    dept=models.ForeignKey(department,on_delete=models.CASCADE)
    salary=models.IntegerField(default=0)
    bonus=models.IntegerField(default=0)
    role=models.ForeignKey(Role, on_delete=models.CASCADE)
    phone=models.IntegerField(default=0)
    

    def __str__(self):
        return "%s %s %s "%(self.first_name,self.last_name,self.phone)


