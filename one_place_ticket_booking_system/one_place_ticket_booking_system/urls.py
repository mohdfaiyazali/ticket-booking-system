from django.contrib import admin
from django.urls import path
from one_place_ticket_booking_system_app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name="index"),
    path('about/', views.about, name="about"),

    path('contact/', views.contact, name="contact"),
    path('view_contact', views.view_contact, name="view_contact"),


    path('admin_login', views.admin_login, name="admin_login"),
    path('admin_home', views.admin_home, name="admin_home"),
    path('add_notification_admin', views.add_notification_admin, name="add_notification_admin"),
    path('view_notifications_admin', views.view_notifications_admin, name='view_notifications_admin'),
    path('delete_notifications/<int:id>', views.delete_notifications, name='delete_notifications'),
    path('admin_logout', views.admin_logout, name="admin_logout"),
    path('admin_change_password', views.admin_change_password, name="admin_change_password"),

    path('StudentListView', views.StudentListView.as_view(), name='student_list'),
    path('<int:pk>/', views.StudentDetailView.as_view(), name='student_detail'),
    path('create/', views.StudentCreateView.as_view(), name='student_create'),
    path('<int:pk>/edit/', views.StudentUpdateView.as_view(), name='student_edit'),
    path('<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student_delete'),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
