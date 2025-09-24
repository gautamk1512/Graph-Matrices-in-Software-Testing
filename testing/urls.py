from django.urls import path
from . import views

app_name = 'testing'

urlpatterns = [
    path('', views.index, name='index'),
    path('graph/<int:graph_id>/', views.graph_detail, name='graph_detail'),
    path('create/', views.create_graph, name='create_graph'),
    path('graph/<int:graph_id>/edit/', views.edit_graph, name='edit_graph'),
    path('graph/<int:graph_id>/manage/', views.manage_nodes_edges, name='manage_nodes_edges'),
    path('create-example/', views.create_example_graph, name='create_example_graph'),
    
    # Authentication URLs
    path('signin/', views.signin_view, name='signin'),
    path('signup/', views.signup_view, name='signup'),
    path('signout/', views.signout_view, name='signout'),
    
    # API endpoints
    path('api/graph/<int:graph_id>/matrix/', views.api_graph_matrix, name='api_graph_matrix'),
    path('api/graph/<int:graph_id>/connection/', views.api_connection_matrix, name='api_connection_matrix'),
    path('api/graph/<int:graph_id>/complexity/', views.api_cyclomatic_complexity, name='api_cyclomatic_complexity'),
]