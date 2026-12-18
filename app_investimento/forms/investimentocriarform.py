from django                     import forms
from decimal import Decimal
from django.core.exceptions     import ValidationError

from app_investimento.models    import InvestimentoCreateModel


class InvestimentoForm(forms.ModelForm):
    class Meta:
        model = InvestimentoCreateModel
        fields = [
            'nome_investimento',
            'tipo_investimento',
            'instituicao_financeira',
            'data_aplicacao',
            'data_vencimento',
            'valor_inicial',
            'taxa_rendimento',
            'observacao',
            'ativo',
        ]

        widgets = {
            'nome_investimento': forms.TextInput( attrs = {
                'class': 'form-control'
            }),
            'tipo_investimento': forms.Select( attrs = {
                'class': 'form-select'
            }),
            'instituicao_financeira': forms.TextInput( attrs ={
                'class': 'form-control'
            }),
            'data_aplicacao': forms.DateInput( attrs = {
                'class': 'form-control',
                'type': 'date'
            }),
            'data_vencimento': forms.DateInput( attrs = {
                'class': 'form-control',
                'type': 'date'
            }),
            'valor_inicial': forms.NumberInput( attrs = {
                'class': 'form-control',
                'step': '0.01',
                'placeholder': '0,00'
            }),
            'taxa_rendimento': forms.NumberInput( attrs = {
                'class': 'form-control',
                'step': '0.01',
                'placeholder': '0,00'
            }),
            'observacao': forms.Textarea( attrs = {
                'class': 'form-control',
                'rows': 3
            }),
            'ativo': forms.CheckboxInput( attrs = {
                'class': 'form-check-input'
            }),
        }

    def clean_valor_inicial(self):
        valor = self.cleaned_data.get('valor_inicial')
        if valor is not None and valor <= Decimal('0.00'):
            raise ValidationError('O valor inicial deve ser maior que zero.')
        return valor

    def clean(self):
        cleaned_data = super().clean()
        data_aplicacao = cleaned_data.get('data_aplicacao')
        data_vencimento = cleaned_data.get('data_vencimento')

        if data_aplicacao and data_vencimento and data_vencimento < data_aplicacao:
            self.add_error(
                'data_vencimento',
                'A data de vencimento não pode ser anterior à data da aplicação.',
            )

        return cleaned_data

