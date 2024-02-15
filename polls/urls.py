from django.urls import path

from . import views

app_name = "polls"
urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
    path("<int:question_id>/report/", views.report, name="report"),
    path("<int:question_id>/reportsubmit/", views.report_submit, name="reportsubmit"),
    path("<int:pk>/reportsubmitconfirm/", views.ReportSubmitConfirmView.as_view(), name="reportsubmitconfirm"),
]
