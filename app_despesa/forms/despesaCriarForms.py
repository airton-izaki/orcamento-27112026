from django             import forms
from app_despesa.models import Despesa, Especie


class DespesaForm(forms.ModelForm):
    class Meta:
        model = Despesa
        fields = [
            'grupo', 
            'especie', 
            'descricao', 
            'local', 
            'data', 
            'forma_pagamento', 
            'origem', 
            'valor', 
            'observacao'
        ]

        widgets ={
            'grupo': forms.Select( attrs = {
                'class':    'form-select',
                'id': 'id_grupo',
            }),
        
            'especie': forms.Select( attrs = {
                'class':    'form-select', 
                'id': 'id_especie',   
            }),

            'descricao': forms.TextInput( attrs = {
                'class':    'form-control',
                'placeholder': 'Descrição do produto',
            }),            

            'local': forms.TextInput( attrs = {
                'class':    'form-control',
                'placeholder': 'Local da compra',
            }),

            'data': forms.DateInput( attrs = {
                'type': 'date', 
                'class': 'form-control',
            }),

            'forma_pagamento': forms.Select( attrs = {
                'class': 'form-select', 
                'id': 'id_forma_pagamento'
            }),

            'origem': forms.Select( attrs = {
                'class': 'form-select',
                'id': 'id_origem'
            }),
            
            'valor': forms.NumberInput( attrs = {
                'class': 'form-control', 
                'step': '0.01'
            }),

            'observacao': forms.Textarea( attrs = {
                'class':    'form-control',
                'rows': 3,
            }),
        }

















































