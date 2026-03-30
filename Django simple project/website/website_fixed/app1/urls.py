from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('players/', views.player_list, name='player_list'),
    path('players/add/', views.add_player, name='add_player'),
    path('players/<int:player_id>/', views.player_detail, name='player_detail'),
    path('players/<int:player_id>/edit/', views.update_player, name='update_player'),
    path('players/<int:player_id>/delete/', views.delete_player, name='delete_player'),
]
