from django.urls import path
from . import views

urlpatterns = [
        path('',views.accueil, name='accueil'),
        path('services/', views.services, name='services'),
        path('realisations/',views.realisations,name='realisations'),
        path('propos/',views.propos,name='propos'),
        path('services/<slug:slug>',views.service_detail,name='service_detail'),
        path('realisations/', views.realisations, name='realisations'),
        path('realisations/<slug:slug>/',views.detail_realisation,name='detail_realisation'),
        path('contact/', views.contact,name='contact'),
        path('dashboard/', views.dashboard, name='dashboard'),
        path('dashboard/services/',views.services_dashboard,name='services_dashboard'),
        path('dashboard/services/ajouter/',views.ajouter_service, name='ajouter_service'),
        path('dashboard/services/modifier/<int:id>/',views.modifier_service, name='modifier_service'),
        path('dashboard/services/supprimer/<int:id>/', views.supprimer_service,   name='supprimer_service'),
        path('dashboard/realisations/', views.realisations_dashboard, name='realisations_dashboard'),
        path( 'dashboard/realisations/ajouter/', views.ajouter_realisation, name='ajouter_realisation'),
        path('dashboard/realisations/modifier/<int:id>/',views.modifier_realisation, name='modifier_realisation'),
        path('dashboard/realisations/supprimer/<int:id>/', views.supprimer_realisation, name='supprimer_realisation'),
        path('dashboard/realisations/<int:id>/galerie/', views.galerie_realisation, name='galerie_realisation'),
        path('dashboard/realisations/<int:id>/ajouter-image/',views.ajouter_image_realisation,name='ajouter_image_realisation'),
        path('dashboard/image/supprimer/<int:id>/',views.supprimer_image_realisation,name='supprimer_image_realisation'),
        path('dashboard/messages/',views.messages_dashboard,name='messages_dashboard'),
        path('dashboard/upload-realisation/',views.upload_realisation_images,name='upload_realisation_images'),
        path('login/',views.login_view,name='login'),
        path('logout/',views.logout_view,name='logout'),

    ]