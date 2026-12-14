from django.urls import path
from . import views

urlpatterns = [
    path("", views.board, name="board"),
    path("api/issues/", views.issue_list, name="issue_list"),
]
