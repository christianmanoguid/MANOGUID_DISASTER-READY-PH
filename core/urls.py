from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name = 'core'  # Add this line to specify the namespace for this app

urlpatterns = [
    # ---------- Pages ----------
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),

    # ---------- Authentication ----------
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup, name='signup'),

    # ---------- Disasters ----------
    path('disasters/', views.disaster_list, name='disaster_list'),
    path('disasters/create/', views.disaster_create, name='disaster_create'),
    path('disasters/<int:pk>/update/', views.disaster_update, name='disaster_update'),
    path('disasters/<int:pk>/delete/', views.disaster_delete, name='disaster_delete'),

    # ---------- Guides ----------
    path('guides/', views.guide_list, name='guide_list'),
    path('guides/create/', views.guide_create, name='guide_create'),
    path('guides/<int:pk>/delete/', views.guide_delete, name='guide_delete'),
    path('guides/<int:guide_id>/add-post/', views.add_post, name='add_post'),

    # ---------- Hotlines ----------
    path('hotlines/', views.hotline_list, name='hotlines'),

    # ---------- Checklist ----------
    path('checklist/', views.checklist_list, name='checklist_list'),
    path('checklist/delete/<int:id>/', views.checklist_delete, name='checklist_delete'),

    # ---------- Community ----------
    path('community/', views.community_list, name='community_list'),
    path('community/create/', views.community_create, name='community_create'),
]

# Serve media and static files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
