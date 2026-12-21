from django.shortcuts import render
from django.views.generic                   import TemplateView, CreateView, ListView
from django.urls                            import reverse_lazy
from django.http                            import JsonResponse
from django.contrib                         import messages



from app_despesa.models                     import Grupo, Especie, Despesa

from app_despesa.forms.grupoForms           import DespesaGrupoForm
from app_despesa.forms.especieForms         import EspecieForm
from app_despesa.forms.despesaCriarForms    import DespesaForm


# ───────────────────────────────────────────────────────────────────────────
# Grupo
# ───────────────────────────────────────────────────────────────────────────
class DespesaCriarGrupoView(CreateView):
    model = Grupo
    form_class = DespesaGrupoForm
    template_name = 'app_despesa/despesaGrupoCriar.html'
    success_url = reverse_lazy('despesa_listar')

    def _is_ajax_request(self):
        return (
            self.request.headers.get('x-requested-with') == 'XMLHttpRequest' or
            'application/json' in self.request.headers.get('Accept', '')
        )

    def form_valid(self, form):
        response = super().form_valid(form)

        if self._is_ajax_request():
            return JsonResponse({
                'status': 'sucesso',
                'titulo': 'Grupo Criado!',
                'mensagem': 'Grupo criado com sucesso!',
                'redirect_url': self.get_success_url(),
            })

        messages.success(self.request, 'Grupo criado com sucesso!')
        return response

    def form_invalid(self, form):
        if self._is_ajax_request():
            erros_finais = [
                f"{campo}: {', '.join(erros)}"
                for campo, erros in form.errors.items()
            ]
       
            return JsonResponse({
                'status': 'erro',
                'mensagem': '\\n'.join(erros_finais)
            },  status = 400)
    
        return super().form_invalid(form)


# ───────────────────────────────────────────────────────────────────────────
# Espécie
# ───────────────────────────────────────────────────────────────────────────   
class DespesaCriarEspecieView(CreateView):
    model = Especie
    form_class = EspecieForm
    template_name = 'app_despesa/despesaEspecieCriar.html'
    success_url = reverse_lazy('despesa_listar')

    def _is_ajax_request(self):
        return (
            self.request.headers.get('x-requested-with') == 'XMLHttpRequest'
            or 'application/json' in self.request.headers.get('Accept', '')
        )

    def form_valid(self, form):
        response = super().form_valid(form)

        if self._is_ajax_request():
            return JsonResponse({
                'status': 'sucesso',
                'titulo': 'Espécie criada!',
                'mensagem': 'Espécie de despesas criada com sucesso!',
                'redirect_url': self.get_success_url(),
            })

        return response

    def form_invalid(self, form):
        if self._is_ajax_request():
            erros_finais = [
                f"{campo}: {', '.join(erros)}" 
                for campo, erros in form.errors.items()
            ]

            return JsonResponse({
                'status': 'erro',
                'mensagem': '<br>'.join(erros_finais)
            }, status = 400)

        return super().form_invalid(form)






class DespesaCriarView(CreateView):
    model = Despesa
    form_class = DespesaForm
    template_name = 'app_despesa/despesaCriar.html'
    success_url = reverse_lazy('despesa_lista')








class DespesaListarView(ListView):
    model = Despesa    
    template_name = 'app_despesa/despesaListar.html'
    context_object_name = 'despesa'
