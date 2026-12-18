from django.db  import models
from decimal    import Decimal

class InvestimentoCreateModel(models.Model):
    TIPO_INVESTIMENTO_CHOICES = [
        ('ACOES', 'Ações'),
        ('CDB', 'CDB'),
        ('FII', 'Fundos Imobiliários'),
        ('FUNDO', 'Fundos de Investimento'),
        ('POUPANCA', 'Poupança'),
        ('PREVIDENCIA', 'Previdência Privada'),
        ('TESOURO', 'Tesouro Direto'),       
    ]

    nome_investimento = models.CharField(
        verbose_name = 'Nome do Investimento',
        max_length   = 100,
        unique       = True,
    )
    tipo_investimento = models.CharField(
        verbose_name = 'Tipo',
        max_length   = 20,
        choices      = TIPO_INVESTIMENTO_CHOICES,
    )
    instituicao_financeira = models.CharField(
        verbose_name = 'Instituição Financeira',
        max_length   = 100,
    )
    data_aplicacao = models.DateField(
        verbose_name = 'Data da Aplicação',
    )
    data_vencimento = models.DateField(
        verbose_name = 'Data do Vencimento',
        blank        = True,
        null         = True,
    )
    valor_inicial = models.DecimalField(
        verbose_name = 'Valor Inicial',
        max_digits   = 11,
        decimal_places = 2,
    )
    taxa_rendimento = models.CharField(
        verbose_name = 'Taxa de Juros',
        max_length = 60, 
        blank = True
    )
    observacao = models.TextField(
        verbose_name    = 'Observação',
        blank           = True,
        default         = '',
    )
    ativo = models.BooleanField(
        verbose_name    = 'Ativo',
        default         = True,
    )
    criado_em = models.DateTimeField(
        auto_now_add    = True,
    )

    class Meta:
        verbose_name = 'Investimento'
        verbose_name_plural = 'Investimentos'
        ordering = ['data_aplicacao', 'id']
        db_table = 'investimento'

    def __str__(self):
        return self.nome_investimento   



class Resgate(models.Model):
    investimento = models.ForeignKey(
        InvestimentoCreateModel, 
        on_delete       = models.CASCADE, 
        related_name    = 'resgates'
    )   
    data_movimentacao = models.DateField(
        verbose_name = 'Data do Vencimento',
        blank        = True,
        null         = True,
    )
    valor_resgate = models.DecimalField(
        max_digits      = 14, 
        decimal_places  = 2
    )
    resgate_total = models.BooleanField(
        verbose_name = 'Resgate Total',
        default      = False,
    )
    observacao = models.TextField(
        verbose_name    = 'Observação',
        blank           = True,
        default         = '',
    )
    atualizado_em = models.DateTimeField(
        auto_now        = True,
    )

    class Meta:
        verbose_name = 'Resgate'
        verbose_name_plural = 'Resgates'
        ordering = ['data_movimentacao', 'id']  
        db_table = 'investimento_resgate' 

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if self.resgate_total and self.investimento.ativo:
            self.investimento.ativo = False
            self.investimento.save(update_fields = ['ativo'])

    def __str__(self):
        return f"Resgate - {self.investimento.nome_investimento} (R$ {self.valor_resgate})"
    

class AtualizacaoSaldo(models.Model):
    aplicacao  = models.ForeignKey(
        InvestimentoCreateModel, 
        on_delete       = models.CASCADE, 
        related_name    = 'atualizacoes'
    )
    data_referencia = models.DateField(
        verbose_name = 'Data de Referência',
        blank        = True,
        null         = True,
    )
    saldo_bruto = models.DecimalField(
         verbose_name = 'Saldo Bruto',
         max_digits     = 14, 
         decimal_places = 2,
    )
    imposto_estimado = models.DecimalField(
         verbose_name   = 'Imposto Estimado',
         max_digits     = 14, 
         decimal_places = 2, 
         default        = Decimal('0.00'))

    class Meta:
        verbose_name = 'Atualização de Saldo'
        verbose_name_plural = 'Atualizações de Saldo'
        constraints = [
            models.UniqueConstraint(
                fields = ['aplicacao', 'data_referencia'],
                name = 'unique_atualizacao_investimento_data',
            )
        ]
        
        ordering = ['-data_referencia', '-id']
        db_table = 'investimento_atualizacao_saldo'

    @property
    def saldo_liquido(self):
        return self.saldo_bruto - self.imposto_estimado

    def __str__(self):
        return f"{self.aplicacao.nome_investimento} - {self.data_referencia}"