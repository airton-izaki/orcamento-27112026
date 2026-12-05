from django.shortcuts import render
from django.views.generic       import TemplateView


class InvestimentoView(TemplateView):
    template_name = 'app_investimento/investimento.html'


