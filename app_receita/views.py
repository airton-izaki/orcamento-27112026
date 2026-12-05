from django.shortcuts import render
from django.views.generic       import TemplateView




class ReceitaView(TemplateView):
    template_name = 'app_receita/receita.html'


