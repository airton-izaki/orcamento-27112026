from decimal            import Decimal
from django.db          import transaction
from django.db.models   import Sum

from app_investimento.models    import InvestimentoCreateModel, Resgate,AtualizacaoSaldo

# ────────────────────────────────────────────────────────────────────────────────
# Calcula o saldo disponível de um investimento até `data_referencia`
# (ou o saldo mais recente, se `data_referencia` for None).
# ────────────────────────────────────────────────────────────────────────────────
def calcular_saldo_disponivel(
    investimento: InvestimentoCreateModel,
    data_referencia = None,
    excluir_resgate_id: int | None = None,
    usar_liquido: bool = False,
) -> Decimal:
    
    atualizacoes_qs = AtualizacaoSaldo.objects.filter(investimento = investimento)
    resgates_qs = Resgate.objects.filter(investimento = investimento)

    if excluir_resgate_id is not None:
        resgates_qs = resgates_qs.exclude(pk = excluir_resgate_id)

    if data_referencia is not None:
        atualizacoes_qs = atualizacoes_qs.filter(data_referencia__lte = data_referencia)
        resgates_qs = resgates_qs.filter(data_movimentacao__lte = data_referencia)

    ultima_atualizacao = atualizacoes_qs.order_by('-data_referencia', '-id').first()

    if ultima_atualizacao:
        if usar_liquido:
            saldo_base = ultima_atualizacao.saldo_bruto - ultima_atualizacao.imposto_estimado
        else:
            saldo_base = ultima_atualizacao.saldo_bruto

        resgates_posteriores = resgates_qs.filter(
            data_movimentacao__gt=ultima_atualizacao.data_referencia
        )
        total_resgates = resgates_posteriores.aggregate(
            total=Sum('valor_resgate')
        )['total'] or Decimal('0.00')

    else:
        saldo_base = investimento.valor_inicial
        total_resgates = resgates_qs.aggregate(
            total=Sum('valor_resgate')
        )['total'] or Decimal('0.00')

    saldo = saldo_base - total_resgates
    return saldo if saldo > Decimal('0.00') else Decimal('0.00')

@transaction.atomic
def registrar_resgate(resgate: Resgate) -> Resgate:
    """
    Salva um resgate e encerra a aplicação (`ativo = False`)
    quando `resgate_total` estiver marcado ou o saldo restante zerar.
    """
    saldo_antes = calcular_saldo_disponivel(
        investimento=resgate.investimento,
        data_referencia=resgate.data_movimentacao,
        excluir_resgate_id=resgate.pk,
    )

    if resgate.valor_resgate == saldo_antes:
        resgate.resgate_total = True

    resgate.save()

    if resgate.resgate_total:
        investimento = resgate.investimento
        investimento.ativo = False
        investimento.save(update_fields=['ativo'])

    return resgate





















