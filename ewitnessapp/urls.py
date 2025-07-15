from django.urls import include, path
from . import views

urlpatterns = [
    path('',views.index),
    path('user_register/',views.user_register),
    path('police_register/',views.police_register),
    path('login/',views.login),
    path('logout/',views.logout),



    path('user_home/',views.user_home),
    path('user_profile/',views.user_profile),
    path('user_edit_profile/',views.user_edit_profile),
    path('user_add_incident/',views.user_add_incident),
    path('user_view_verified_details/',views.user_view_verified_details),
    path('user_view_case_status/',views.user_view_case_status),
    path('user_view_patient_condition/',views.user_view_patient_condition),
    path('user_add_feedback/',views.user_add_feedback),
    path('user_search_patient_condition/',views.user_search_patient_condition),
    






    path('police_home/',views.police_home),
    path('police_profile/',views.police_profile),
    path('police_edit_profile/',views.police_edit_profile),
    path('police_view_incident_details/',views.police_view_incident_details),
    path('police_verify_incident/',views.police_verify_incident),
    path('police_view_verified_details/',views.police_view_verified_details),
    path('police_add_report/',views.police_add_report),
    path('police_view_updated_details/',views.police_view_updated_details),
    path('police_close_case/',views.police_close_case),
    path('police_view_closed_cases/',views.police_view_closed_cases),
    path('police_view_hospital/',views.police_view_hospital),
    path('police_inform_hospital/',views.police_inform_hospital),
    path('police_view_confirmed_information/',views.police_view_confirmed_information),
    path('police_view_patient_condition/',views.police_view_patient_condition),





    path('admin_home/',views.admin_home),
    path('admin_view_police/',views.admin_view_police),
    path('admin_view_user/',views.admin_view_user),
    path('admin_approve_police/',views.admin_approve_police),
    path('admin_reject_police/',views.admin_reject_police),
    path('admin_add_hospital/',views.admin_add_hospital),
    path('admin_view_hospital/',views.admin_view_hospital),
    path('admin_edit_hospital/',views.admin_edit_hospital),
    path('admin_delete_hospital/',views.admin_delete_hospital),
    path('admin_view_information/',views.admin_view_information),
    path('admin_confirm_information/',views.admin_confirm_information),
    path('admin_view_confirmed_information/',views.admin_view_confirmed_information),
    path('admin_update_condition/',views.admin_update_condition),
    path('admin_view_incident_details/',views.admin_view_incident_details),
    path('admin_view_case_status/',views.admin_view_case_status),
    path('admin_view_feedback/',views.admin_view_feedback),






]
