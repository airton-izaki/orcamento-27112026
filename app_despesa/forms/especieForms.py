from django             import forms
from app_despesa.models import Especie


class EspecieForm(forms.ModelForm):
    class Meta:
        model = Especie

        fields = [
            'grupo',
            'nomeEspecie'
        ]

        widgets = {
            'grupo': forms.Select( attrs = {
                'class':    'form-select',                
            }),
            'nomeEspecie': forms.TextInput( attrs = {
                'class':    'form-control',                
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['grupo'].empty_label = 'Selecione um grupo'

        for field_name, field in self.fields.items():
            if self.errors.get(field_name):
                classes_atuais = field.widget.attrs.get('class', '')
                if 'is-invalid' not in classes_atuais.split():
                    field.widget.attrs['class'] = f"{classes_atuais} is-invalid".strip()
