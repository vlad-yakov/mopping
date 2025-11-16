from django.db import models
from django.contrib.postgres.fields import ArrayField

class Order(models.Model):
    class Meta:
        db_table = 'Order'  
    byservice = models.ForeignKey(
    'Service',
    on_delete = models.PROTECT, #нужно обработать ошибку ProtectedError)
    related_name='+'
    )
    begindate = models.DateTimeField(auto_now_add = True)
    enddate = models.DateTimeField() 
    fullprice = models.IntegerField(blank = False)
    fio = models.CharField(max_length = 100, blank = False)
    email = models.EmailField(max_length = 64)
    adress = models.TextField(blank = False)
    phonenum = models.IntegerField(blank = False)
    paystate = models.BooleanField() #обрабатывается на бэке данными из Transaction.response
    
class Service(models.Model):
    class Meta:
        db_table = 'Service'
    
    name = models.CharField(max_length = 64, blank = False)
    price = models.IntegerField(blank = False)
    startdate = models.DateTimeField(auto_now_add = True)
    interval = models.DurationField() #тип данных interval, работаем с ним в бэке
    tariff = models.IntegerField()
    active = models.BooleanField(default = True)
    
class Transaction(models.Model):
    class Meta:
        db_table = 'Transaction'

    orderid = models.ManyToManyField(
    'Order',
    related_name='transact',
    db_table = 'corrorder'
    )#изменять с помощью поля RelatedManager
    cost = models.IntegerField(blank = False)
    datatime = models.DateTimeField(auto_now_add = True)
    paydate = models.DateTimeField()
    response = models.CharField(max_length = 64)

class Feedback(models.Model):
    class Meta:
        db_table = 'Feedback'
    
    forename = models.CharField(max_length = 100, blank = False)
    telephone = models.IntegerField(blank = False)
    mail = models.CharField(max_length = 64)
    message = models.TextField(blank = False)



