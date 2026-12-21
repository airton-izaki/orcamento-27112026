from decimal                    import Decimal

from django.views.generic       import TemplateView, CreateView, ListView
from django.urls                import reverse_lazy
from django.contrib             import messages
from django.db.models           import Sum, Count


from .forms.investimentocriarform   import InvestimentoForm
from .forms.resgateform             import ResgateForm
from .models                        import InvestimentoCreateModel, Resgate



class InvestimentoView(ListView):
    model = InvestimentoCreateModel
    template_name = 'app_investimento/investimento.html'
    context_object_name = 'investimentos'

    def get_queryset(self):
        investimentos = super().get_queryset()

        tipo = self.request.GET.get('tipo_investimento')
        instituicao = self.request.GET.get('instituicao_financeira')
        ativo = self.request.GET.get('ativo')

        data_inicio = self.request.GET.get('data_inicio')
        data_fim = self.request.GET.get('data_fim')

        if tipo:
            investimentos = investimentos.filter(
                tipo_investimento=tipo
            )

        if instituicao:
            investimentos = investimentos.filter(
                instituicao_financeira=instituicao
            )

        if ativo in ['True', 'False']:
            investimentos = investimentos.filter(
                ativo=(ativo == 'True')
            )

        if data_inicio:
            investimentos = investimentos.filter(
                data_aplicacao__gte=data_inicio
            )

        if data_fim:
            investimentos = investimentos.filter(
                data_aplicacao__lte=data_fim
            )

        return investimentos.order_by('-data_aplicacao', '-id')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        investimentos = self.object_list

        total_investido = (
            investimentos.aggregate(
                total = Sum('valor_inicial')
            )['total'] or Decimal('0.00')
        )

        investimentos_ativos = investimentos.filter(
            ativo = True
        )

        total_ativos = (
            investimentos_ativos.aggregate(
                total=Sum('valor_inicial')
            )['total'] or Decimal('0.00')
        )

        quantidade_investimentos = investimentos.count()
        quantidade_ativos = investimentos_ativos.count()

        instituicoes = (
            InvestimentoCreateModel.objects
            .order_by('instituicao_financeira')
            .values_list(
                'instituicao_financeira',
                flat=True
            )
            .distinct()
        )

        context['total_investido'] = total_investido
        context['total_ativos'] = total_ativos
        context['quantidade_investimentos'] = quantidade_investimentos
        context['quantidade_ativos'] = quantidade_ativos
        context['form'] = InvestimentoForm()
        context['instituicoes'] = instituicoes
        context['tipos_investimento'] = (
            InvestimentoCreateModel.TIPO_INVESTIMENTO_CHOICES
        )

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








