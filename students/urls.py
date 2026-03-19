from django.urls import path, include
from.views import studentList
from .views import StudentsListView, studentList, StudentsDetailView, StudentsCreateView , StudentsUpdateView, StudentsDeleteView

from rest_framework.routers import DefaultRouter
from .views import StudentsViewsets

router = DefaultRouter()

router.register('list', StudentsViewsets)

urlpatterns = [
    path("all-students", studentList),
    path("list", StudentsListView.as_view(), name= 'list'),
    path("details/<int:pk>", StudentsDetailView.as_view(), name='details'),
    path("create", StudentsCreateView.as_view(), name='create_student'),
    path("update/<int:pk>", StudentsUpdateView.as_view(), name='update'),
    path("delete/<int:pk>", StudentsDeleteView.as_view(), name='delete'),
    path("api/", include(router.urls))
                            



]
