from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from .import views
urlpatterns = [
    path('home/',views.home,name='home'),
    path('courses/',views.home,name='courses'),
    path('registration/',views.registration,name='registration'),
    path('placements/',views.home,name='placements'),
    path('login/',views.login_view,name='login'),
    path('reviews/',views.home,name='reviews'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    # path('verify-otp/', views.verify_otp, name='verify_otp')
    path('first-time-login/', views.first_time_login, name='first_time_login'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('set-password/', views.set_password, name='set_password'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('forgot-verify-otp/', views.forgot_verify_otp, name='forgot_verify_otp'),
    path('forgot-set-password/', views.forgot_set_password, name='forgot_set_password'),
    path('search-courses/', views.search_courses, name='search_courses'),
    path('my-courses/', views.my_courses, name='my_courses'),
    path('profile/', views.profile, name='profile'),
    path('change-password/', views.change_password, name='change_password'),
    path('enroll/<int:course_id>/', views.enroll_course, name='enroll_course'),
    path('remove/<int:course_id>/', views.remove_course, name='remove_course'),
    path('logout/', views.logout_view, name='logout')
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)