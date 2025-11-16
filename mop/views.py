from django.shortcuts import render
from django.http import HttpResponse
from django.views import View

#использовать функцию render, которая автоматически найдет нужный шаблон в templates/
class Landing(View):
    def get(self, request):
        return render(request, '../templates/mop/Landing.html')
        
class Order(View):
    def get(self, request):
        return render(request, '../templates/mop/Order.html')

class Feedback(View):
    def get(self, request):
        return render(request, '../templates/mop/Feedback.html')

class Paying(View):
    def get(self, request):
        return render(request, '../templates/mop/Paying.html')

