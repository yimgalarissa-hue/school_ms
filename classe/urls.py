from django.urls import path
from.views import classeList
from .views import classeListView 
urlpatterns = [
    # path("all-classe", classeList),
    path("list", classeListView.as_view())

]