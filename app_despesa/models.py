from django.db import models
from django.core.exceptions         import ValidationError
from django.db.models               import Sum

from decimal                        import Decimal, ROUND_HALF_UP
from dateutil                       import relativedelta









# ────────────────────────────────────────────────────────────────────
# Grupo de despesa
# ────────────────────────────────────────────────────────────────────
class Grupo(models.Model):
    nomeGrupo = models.CharField(
        verbose_name = 'Grupo de Despesa',
        max_length   = 50,
        unique       = True, 
    )

    class Meta:
        verbose_name = 'Grupo de Despesa'
        verbose_name_plural = 'Grupos de Despesas'
        ordering = ['nomeGrupo']
        db_table = 'grupo'

    def clean(self):
        if self.nomeGrupo:
            nome_limpo = self.nomeGrupo.strip().title()

            existe = (
                Grupo.objects.filter(nomeGrupo__iexact = nome_limpo)
                .exclude(pk = self.pk)
                .exists()
            )

        if existe:
            raise ValidationError({
                'nomeGrupo': 'Já existe um grupo com esse nome.'
            })

    def save(self, *args, **kwargs):
        if self.nomeGrupo:
            self.nomeGrupo = self.nomeGrupo.strip().title()

        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nomeGrupo}"


# ────────────────────────────────────────────────────────────────────
# Espécie de despesa 
# ────────────────────────────────────────────────────────────────────
class Especie(models.Model):
    grupo = models.ForeignKey(
        'Grupo',
        verbose_name  ='Grupo de Despesa',
        on_delete     = models.RESTRICT,
        db_constraint = True,
        null          = False,
        related_name  = "especies",
    )

    nomeEspecie = models.CharField(
        verbose_name = 'Espécie',
        max_length   = 50,
        unique       = True,
        blank        = False,
        null         = False,
    )

    class Meta:
        verbose_name = 'Espécie de Despesa'
        verbose_name_plural = 'Espécies de Despesas'
        ordering = ['nomeEspecie']
        db_table = 'especie'


    def clean(self):
        if self.nomeEspecie:
            nome_limpo = self.nomeEspecie.strip().title()
            existe = (
                Especie.objects.filter(
                    nomeEspecie__iexact = nome_limpo
                )
                .exclude( pk = self.pk)
                .exists()
            )

        if existe:
            raise ValidationError({
                'nomeEspecie': 'Já existe uma espécie com esse nome.'
            })

    def save(self, *args, **kwargs):
        if self.nomeEspecie:
            self.nomeEspecie = self.nomeEspecie.strip().title()

        self.full_clean()
        super().save(*args, **kwargs)


    def __str__(self):
        return self.nomeEspecie


# ──────────────────────────────────────────────────────────────────────
# Criar Despesas
# ──────────────────────────────────────────────────────────────────────
class Despesa(models.Model):

    CHOICE_PAGAMENTO = [
        ('DINHEIRO', 'Dinheiro'),
        ('DEBITO', 'Débito em Conta'),
        ('CARTAO', 'Cartão de Crédito')
    ]

    CHOICE_ORIGEM = [
        ('NACIONAL', 'Nacional'),
        ('INTERNACIONAL', 'Internacional'),
    ]

    grupo = models.ForeignKey(
        'Grupo',
        verbose_name    = "Grupo de Despesa",
        on_delete       = models.RESTRICT,
        db_constraint   = True,
        null            = False,
        related_name    = 'despesa_gupo',
    )

    especie = models.ForeignKey(
        'Especie',
        verbose_name  = 'Espécie',
        on_delete     = models.RESTRICT,
        db_constraint = True,
        null          = False,
        related_name  = "despesas_especie",
    )

    descricao = models.CharField(
        verbose_name  = 'Descrição',
        max_length    = 100,
        blank         = False,
        null          = False,
    )

    local = models.CharField(
        verbose_name  = 'Local',
        max_length    = 100,
        blank         = True,       
    )

    data = models.DateField(
        verbose_name = 'Data',
        blank        = False,
        null         = False,
    )

    forma_pagamento = models.CharField(
        verbose_name = 'Forma de Pagamento',
        max_length   =  50,
        choices      = CHOICE_PAGAMENTO,
        default      = 'DINHEIRO',
    )

    origem = models.CharField(
        verbose_name = 'Origem da Compra',
        max_length   = 15,
        choices      = CHOICE_ORIGEM,
        default      = 'NACIONAL',
    )

    valor = models.DecimalField(
        verbose_name   = 'Valor',
        max_digits     = 12,
        decimal_places = 2,
    )

    observacao = models.TextField(
        blank = True,
        null  = True
    )

    class Meta:
        verbose_name        = 'Despesa'
        verbose_name_plural = 'Despesas'
        ordering            = ['-data']
        db_table            = 'despesa'

    def __str__(self):
        return f"{self.descricao}"




















