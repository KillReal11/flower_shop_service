from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("card/<slug:slug>/", views.card, name="card"),
    path("catalog/", views.catalog, name="catalog"),
    path("quiz/", views.quiz_event, name="quiz"),
    path("quiz-step/", views.quiz_budget, name="quiz_step"),
    path("result/", views.quiz_result, name="result"),
]
