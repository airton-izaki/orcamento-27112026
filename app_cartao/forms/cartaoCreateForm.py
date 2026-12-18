from django                             import forms
from django.core.exceptions             import ValidationError
from app_cartao.models                  import CartaoCreate

from app_cartao.services.cartao_service import validar_cartao_principal



class CartaoCreateForm(forms.ModelForm):
    class Meta:
        model = CartaoCreate
        fields = [
            'cartao_principal', 
            'titular', 
            'banco', 
            'nome_cartao', 
            'bandeira', 
            'categoria',
            'final', 
            'limite', 
            'dia_vencimento', 
            'dia_limite', 
            'status', 
            'tipo_cartao', 
            'virtual',
            'observacao'
        ]

        widgets ={
            'cartao_principal':  forms.Select( attrs = {
                'class': 'form-select',
            }), 
            'titular': forms.TextInput( attrs = {
                'class': 'form-control',
                'placeholder': 'Nome'
            }), 
            'banco': forms.TextInput( attrs = {
                'class': 'form-control',
                'placeholder': 'Banco emissor',
            }), 
            'nome_cartao':  forms.TextInput( attrs = {
                'class': 'form-control',
                'placeholder': 'Nome do cartão',
            }), 
            'bandeira':  forms.Select( attrs = {
                'class': 'form-select'
            }), 
            'categoria': forms.TextInput( attrs = {
                'class': 'form-control',
                'placeholder': 'Ex.: Gold, Platinum, Black'
            }),
            'final':  forms.TextInput( attrs = {
                'class': 'form-control',                
                'maxlength': '4',
            }), 
            'limite':  forms.NumberInput( attrs = {
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }), 
            'dia_vencimento':  forms.NumberInput( attrs = {
                'class': 'form-control',
                'min': 1,
                'max': 31,    
                'placeholder': 'Dia do Vencimento',            
            }), 
            'dia_limite':  forms.NumberInput( attrs = {
                'class': 'form-control',
                'min': 1,
                'max': 31,
                'placeholder': 'Melhor dia de compra',
            }), 
            'status':  forms.Select( attrs = {
                'class': 'form-select'
            }), 
            'tipo_cartao':  forms.Select( attrs = {
                'class': 'form-select'
            }), 
            'virtual':  forms.CheckboxInput( attrs = {
                'class': 'form-check-input'
            }),
            'observacao':  forms.Textarea( attrs = {
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Observação',
            }),
        }

        help_texts = {
            'final': 'Digite os 4 últimos números',
            'dia_vencimento': 'Dia da fatura',
            'dia_limite': 'Melhor dia de compra'
        }




    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['cartao_principal'].queryset = CartaoCreate.objects.filter(
            tipo_cartao = 'TITULAR'
        )
        self.fields['cartao_principal'].required = False

        if self.is_bound:
            for nome_campo, campo in self.fields.items():
                if nome_campo in self.errors:
                    classe_atual = campo.widget.attrs.get('class', '')

                    if 'is-invalid' not in classe_atual.split():
                        campo.widget.attrs['class'] = f'{classe_atual} is-invalid'.strip()



    def clean(self):
        cleaned_data = super().clean()
        tipo_cartao = cleaned_data.get('tipo_cartao')
        cartao_principal = cleaned_data.get('cartao_principal')

        if tipo_cartao:
            try:
                validar_cartao_principal(
                    tipo_cartao      = tipo_cartao,
                    cartao_principal = cartao_principal,
                    instancia        = self.instance,
                )

            except ValidationError as exc:
                self.add_error('cartao_principal', exc)

        return cleaned_data













