from django.core.exceptions import ValidationError
from django.db import transaction

TIPOS_EXIGEM_TITULAR = {'DEPENDENTE', 'ESTUDANTE'}

def validar_cartao_principal(tipo_cartao, cartao_principal, instancia = None):
    if tipo_cartao in TIPOS_EXIGEM_TITULAR:
        if not cartao_principal:
            raise ValidationError(
                'Selecione um cartão titular para cartões Dependente ou Estudante.'
            )

        if cartao_principal.tipo_cartao != 'TITULAR':
            raise ValidationError(
                'O cartão principal deve possuir o tipo Titular.'
            )

        if instancia and instancia.pk and cartao_principal.pk == instancia.pk:
            raise ValidationError(
                'Cartões Dependente ou Estudante não podem apontar para si mesmos.'
            )

    elif tipo_cartao == 'TITULAR':
        if instancia and instancia.pk and cartao_principal and cartao_principal.pk != instancia.pk:
            raise ValidationError(
                'Um cartão Titular deve apontar apenas para si mesmo.'
            )


def aplicar_regra_titular_apos_salvar(cartao):
    if cartao.tipo_cartao != 'TITULAR':
        return cartao

    if cartao.cartao_principal_id != cartao.pk:
        cartao.cartao_principal = cartao
        cartao.save(update_fields = ['cartao_principal', 'atualizado_em'])

    return cartao


def salvar_cartao(cartao, *, validar=True):
    with transaction.atomic():
        if validar:
            cartao.full_clean()

        cartao.save()

        return aplicar_regra_titular_apos_salvar(cartao)

    