from django                     import forms
from decimal                    import Decimal
from django.core.exceptions     import ValidationError

from app_investimento.models    import Resgate, InvestimentoCreateModel
from app_investimento.service.saldodisponivel   import calcular_saldo_disponivel, registrar_resgate

class ResgateForm(forms.ModelForm):
    class Meta:
        model = Resgate
        fields = [
            'investimento',
            'data_movimentacao',
            'valor_resgate',
            'resgate_total',
            'observacao',
        ]

        widgets = {
            'investimento': forms.Select( attrs = {
                'class': 'form-select',
            }), 
            'data_movimentacao': forms.DateInput( attrs = {
                'class': 'form-control',
                'type': 'date'
            }),
            'valor_resgate': forms.NumberInput( attrs = {
                'class': 'form-control',
                'step': '0.01',
                'placeholder': '0,00'
            }),
            'resgate_total': forms.CheckboxInput( attrs = {
                'class': 'form-check-input',                
            }),
            'observacao': forms.Textarea( attrs = {
                'class': 'form-control',
                'rows': 3
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        qs = InvestimentoCreateModel.objects.filter(ativo = True)

        if self.instance and self.instance.pk and self.instance.investimento_id:
            qs = (qs | InvestimentoCreateModel.objects.filter(pk = self.instance.investimento_id)).distinct()

        self.fields['investimento'].queryset = qs


    def clean_valor_resgate(self):        
        valor = self.cleaned_data.get('valor_resgate')

        if valor is not None and valor <= Decimal('0.00'):
            raise ValidationError('O valor do resgate deve ser maior que zero.')
        
        return valor

    def clean(self):
        cleaned_data = super().clean()
        investimento = cleaned_data.get('investimento')
        data_movimentacao = cleaned_data.get('data_movimentacao')
        valor_resgate = cleaned_data.get('valor_resgate')
        resgate_total = cleaned_data.get('resgate_total')

        if investimento and data_movimentacao:
            if data_movimentacao < investimento.data_aplicacao:
                self.add_error(
                    'data_movimentacao',
                    'A data do resgate não pode ser anterior à data da aplicação.',
                )

        if investimento and valor_resgate is not None:
            excluir_resgate_id = self.instance.pk if self.instance and self.instance.pk else None
            saldo_restante = calcular_saldo_disponivel(
                investimento=investimento,
                data_referencia=data_movimentacao,
                excluir_resgate_id=excluir_resgate_id,
            )

            if valor_resgate > saldo_restante:
                self.add_error(
                    'valor_resgate',
                    f'O valor do resgate (R$ {valor_resgate}) é maior que o saldo disponível (R$ {saldo_restante}).',
                )

            elif resgate_total and valor_resgate < saldo_restante:
                self.add_error(
                    'resgate_total',
                    f'Para resgate total, o valor deve corresponder ao saldo restante (R$ {saldo_restante}) ou desmarque a opção.',
                )
        return cleaned_data