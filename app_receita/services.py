from decimal                   import Decimal
from django.db.models           import Sum
from django.utils.dateparse     import parse_date

from app_receita.models         import Receita




def filtrar_receitas(
    titular = None,
    categoria = None,
    fonte = None,
    data_inicial = None,
    data_final = None,
):

    """
    Retorna as receitas conforme os filtros informados.
    """
    queryset = Receita.objects.all()

    # Filtro por titular
    if titular:
        queryset = queryset.filter(
            titular = titular
        )

    # Filtro por categoria
    if categoria:
        queryset = queryset.filter(
            categoria = categoria
        )

    # Filtro por fonte pagadora
    if fonte:
        queryset = queryset.filter(
            fonte = fonte
        )

    # Filtro por data inicial
    if data_inicial:
        data = parse_date(data_inicial)

        if data:
            queryset = queryset.filter(
                data_recebimento__gte = data
            )

    # Filtro por data final
    if data_final:
        data = parse_date(data_final)

        if data:
            queryset = queryset.filter(
                data_recebimento__lte = data
            )

    return queryset


def calcular_total_receitas(queryset):

    """
    Calcula o valor total das receitas.
    """

    resultado = queryset.aggregate(
        total = Sum('valor')
    )

    return resultado['total'] or Decimal('0.00')



def contar_receitas(queryset):

    """
    Retorna a quantidade de receitas.
    """

    return queryset.count()

