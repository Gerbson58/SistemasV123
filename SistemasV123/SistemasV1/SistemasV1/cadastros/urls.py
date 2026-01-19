from django.urls import path
from views import Produto, Atividade
from views import ProdutoUpdate, AtividadeUpdate, CampoListView

from django.urls import path
from . import views

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    # Outras URLs relacionadas a contas de usuário
]


urlpatterns = [
    path('cadastrar/produto/', Produto.as_view(),name="cadastrar-produto"),    
    path('cadastrar/atividade/', Atividade.as_view(),name="cadastrar-atividade"),    
    path('editar/produto/', ProdutoUpdate.as_view(),name="editar-produto"),    
    path('editar/atividade/', AtividadeUpdate.as_view(),name="editar-atividade"),
    
    #==== Lista View
    path('listar/campo/', CampoListView.as_view(),name="listar-campo"),
    
]