from django.shortcuts import render
from django.views.generic       import TemplateView,CreateView
from django.urls                        import reverse_lazy
from app_cartao.forms.cartaoCreateForm  import CartaoCreateForm

from app_cartao.models                  import CartaoCreate


class CartaoView(TemplateView):
    template_name = 'app_cartao/cartao.html'






class CartaoCreateView(CreateView):
    model = CartaoCreate
    form_class = CartaoCreateForm
    template_name = 'app_cartao/cartaoCreate.html'
    success_url = reverse_lazy('cartao')