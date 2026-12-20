"""
URL configuration for projeto_orcamento project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from app_home.views                 import HomeView
from app_despesa.views              import (
                                                DespesaCriarGrupoView, 
                                                DespesaCriarView, 
                                                DespesaListarView,
                                                DespesaCriarEspecieView,
                                            )

from app_investimento.views         import (
                                                InvestimentoView
                                            )


from app_cartao.views               import (
                                                CartaoView,
                                                CartaoCreateView
                                            )

from app_investimento.views         import (
                                                InvestimentoCreateView,
                                                ResgateView,
                                            )

from app_receita.views              import (
                                                ReceitaView,
                                                ReceitaCriarView,
                                            )





urlpatterns = [
    path('admin/', admin.site.urls),

    # Página home
    path('',                        HomeView.as_view(),                 name = 'index'),

    # Despesas
    path('despesa/criar/',          DespesaCriarView.as_view(),         name = 'despesa_criar'),
    path('despesa/listar/',         DespesaListarView.as_view(),        name = 'despesa_listar'),
    path('despesa/grupo/',          DespesaCriarGrupoView.as_view(),    name = 'criar_grupo'),
    path('despesa/especie/',        DespesaCriarEspecieView.as_view(),  name = 'criar_especie'),

    # Investimento
    path('investimento/',           InvestimentoView.as_view(),         name = 'investimento'),
    path('investimento/criar/',     InvestimentoCreateView.as_view(),   name = 'investimento_criar'),
    path('investimento/resgate/',   ResgateView.as_view(),              name = 'investimento_resgate'),


    # Cartão de Crédito
    path('cartao/',                 CartaoView.as_view(),               name = 'cartao'),
    path('cartao/criar/',           CartaoCreateView.as_view(),         name = 'cartao_criar'),



    # Receita
    path('receita/',                ReceitaView.as_view(),              name = 'receita'),
    path('receita/criar',           ReceitaCriarView.as_view(),         name = 'receita_criar'),






]
