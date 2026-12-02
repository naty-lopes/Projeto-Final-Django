from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns=[
path('',views.inicio,name='inicio'),path('cadastro/',views.cadastro,name='cadastro'),
path('login/',auth_views.LoginView.as_view(template_name='login.html',redirect_authenticated_user=True),name='login'),
path('sair/',views.sair,name='sair'),path('painel/',views.painel,name='painel'),
path('excluir/<int:pk>/', views.excluir_chamado, name='excluir_chamado'),
path('novo/',views.novo,name='novo'),path('chamado/<int:pk>/',views.detalhe,name='detalhe'),
path('administrar/',views.administrar,name='administrar')]
