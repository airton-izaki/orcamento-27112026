from django.db import models
from django.core.validators         import MinValueValidator, MaxValueValidator, RegexValidator

from app_cartao.services.cartao_service import salvar_cartao, validar_cartao_principal




class CartaoCreate(models.Model):
    CHOICE_STATUS_CARTAO = [
        ('ATIVO', 'Ativo'),
        ('INATIVO', 'Inativo'),
    ]
        
    CHOICE_BANDEIRA_CARTAO = [
        ('ELO', 'Elo'),
        ('MASTERCARD', 'Mastercard'),
        ('VISA', 'Visa'),
    ]

    CHOICE_TIPO_CARTAO = [
        ('DEPENDENTE', 'Dependente'),
        ('ESTUDANTE', 'Estudante'),
        ('TITULAR', 'Titular'),
    ]

    cartao_principal = models.ForeignKey(
        'self',
        verbose_name = 'Titular (se for dependente)',
        on_delete    = models.CASCADE,
        null         = True,
        blank        = True,
        related_name = 'dependentes',
    )

    titular = models.CharField(
        verbose_name = 'Nome impresso no cartão',
        max_length   = 100,
        blank        = False,
        null         = False,
    )

    banco = models.CharField(
        verbose_name  = 'Banco Emissor',
        max_length    = 50,
        blank         = False,
        null          = False,
    )

    nome_cartao = models.CharField(
        verbose_name = 'Nome do cartão',
        max_length   = 100,
        blank        = False,
        null         = False,
    )

    bandeira = models.CharField(
        verbose_name = 'Bandeira',
        max_length   = 50,
        choices      = CHOICE_BANDEIRA_CARTAO
    )

    categoria = models.CharField(
        verbose_name = 'Categoria (Ex: Nanquim, Black)',
        max_length   = 50,
        blank        = True,
        null         = True,
    )

    final = models.CharField(
        verbose_name = 'Final do cartão',
        max_length   = 4,
        validators   = [RegexValidator(r'^\d{4}$', 'Digite exatamente 4 dígitos numéricos')],
    )

    limite = models.DecimalField(
        verbose_name    = 'Limite de Compra',
        max_digits      = 10,
        decimal_places  = 2
    )

    dia_vencimento = models.PositiveIntegerField(
        verbose_name = 'Dia de Vencimento',
        validators   = [
            MinValueValidator(1, 'Dia deve ser entre 1 e 31'),
            MaxValueValidator(31, 'Dia deve ser entre 1 e 31')
        ],
    )

    dia_limite = models.PositiveIntegerField(
        verbose_name = 'Dia de Fechamento (Melhor dia de compra)',
        validators   = [
            MinValueValidator(1, 'Dia deve ser entre 1 e 31'),
            MaxValueValidator(31, 'Dia deve ser entre 1 e 31')
        ],
    )

    status = models.CharField(
        verbose_name = 'Status',
        max_length   = 10,
        choices      = CHOICE_STATUS_CARTAO,
        default      = 'ATIVO',
    )

    tipo_cartao = models.CharField(
        verbose_name = 'Tipo de cartão',
        max_length   = 20,
        choices      = CHOICE_TIPO_CARTAO,
        default      = 'TITULAR',
    )

    virtual = models.BooleanField(
        verbose_name = 'Cartão Virtual',
        default      = False,
        help_text    = 'Marque sim se for cartão virtual',
    )

    observacao = models.TextField(
        verbose_name = 'Observações',
        blank        = True,
        null         = True
    )
    
    criado_em = models.DateField(
        verbose_name = 'Data da criação',
        auto_now_add = True
    )

    atualizado_em = models.DateField(
        verbose_name = 'Última atualização',
        auto_now     = True,
    )

    class Meta:
        verbose_name        = 'Cartão'
        verbose_name_plural = 'Cartões'
        ordering            = ['nome_cartao']
        db_table            = 'cartao'
        constraints         = [
            models.UniqueConstraint(
                fields = ['banco', 'bandeira', 'final'],
                name   = 'unique_cartao_fisico'
            )
        ]

    def __str__(self):
        return f'{self.nome_cartao} - {self.final}'

    def clean(self):
        super().clean()
        validar_cartao_principal(
            tipo_cartao      = self.tipo_cartao,
            cartao_principal = self.cartao_principal,
            instancia        = self,
        )

    # Evita recursão infinita quando salvar_cartao chama cartao.save() com update_fields
    def save(self, *args, **kwargs):
        if kwargs.get('update_fields'):
            super().save(*args, **kwargs)

            return

        validar_antes = kwargs.pop('validar', True)
        salvar_cartao(self, validar=validar_antes)
        