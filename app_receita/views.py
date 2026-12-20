from django.shortcuts                   import render
from django.views.generic               import TemplateView, CreateView, ListView
from django.urls                        import reverse_lazy


from app_receita.forms.receitaCriarForms import ReceitaCriarForm
from app_receita.models                  import Receita
from app_receita.services                import filtrar_receitas, calcular_total_receitas, contar_receitas




class ReceitaView(ListView):
    model = Receita
    template_name = 'app_receita/receita.html'
    context_object_name  = 'receita'

    def get_queryset(self):
        return filtrar_receitas(
            titular = self.request.GET.get('titular'),
            categoria = self.request.GET.get('categoria'),
            fonte = self.request.GET.get('fonte'),
            data_inicial = self.request.GET.get('data_inicial'),
            data_final = self.request.GET.get('data_final'),
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        receitas = self.object_list

        # Indicadores financeiros
        context['total_receita'] = (
            calcular_total_receitas(receitas)
        )

        context['quantidade_receita'] = (
            contar_receitas(receitas)
        )
        
        # Filtros selecionados
        context['titular_selecionado'] = (
            self.request.GET.get('titular', '')
        )

        context['categoria_selecionada'] = (
            self.request.GET.get('categoria', '')
        )

        context['fonte_selecionada'] = (
            self.request.GET.get('fonte', '')
        )

        context['data_inicial'] = (
            self.request.GET.get('data_inicial', '')
        )

        context['data_final'] = (
            self.request.GET.get('data_final', '')
        )

        # Opções dos filtros
        context['titulares'] = Receita.CHOICE_TITULAR
        context['categorias'] = Receita.CHOICE_CATEGORIA

        return context
    


class ReceitaCriarView(CreateView):
    model = Receita
    form_class = ReceitaCriarForm
    template_name = 'app_receita/receitacriar.html'
    success_url = reverse_lazy('receita')





