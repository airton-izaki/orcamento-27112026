from django.views.generic       import TemplateView, CreateView
from django.urls                import reverse_lazy
from django.contrib             import messages






from .forms.investimentocriarform   import InvestimentoForm
from .forms.resgateform             import ResgateForm
from .models                        import InvestimentoCreateModel, Resgate

class InvestimentoView(TemplateView):
    template_name = 'app_investimento/investimento.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = InvestimentoForm()
        return context





class InvestimentoCreateView(CreateView):
    model = InvestimentoCreateModel
    form_class = InvestimentoForm
    template_name = 'app_investimento/investimento.html'
    success_url = reverse_lazy('investimento')

    def form_valid(self, form):
        messages.success(self.request, 'Investimento cadastrado com sucesso.')
        return super().form_valid(form)








class ResgateView(CreateView):
    model = Resgate
    form_class = ResgateForm
    template_name = 'app_investimento/resgate.html'
    success_url = reverse_lazy('investimento')








