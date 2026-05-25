from django.urls import path
from .views import GroupListView,GroupCreateView,GroupDetailsView
urlpatterns = [
    path("groups/list",GroupListView.as_view(),name="group-list"),
    path("groups/create",GroupCreateView.as_view(),name="group-create"),
    path("groups/details/<int:group_id>",GroupDetailsView.as_view(),name="group-details"),


]
