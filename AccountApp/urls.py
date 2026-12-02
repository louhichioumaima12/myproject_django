from django.urls import path

from .views import (
    AddSpecialityView,
    ListSpecialitiesView,
    detailsSpeciality,
    home,
)

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('specialities/', ListSpecialitiesView.as_view(), name='listSpecialities'),
    path('speciality/<int:id>/', detailsSpeciality, name='detailsSpeciality'),
    path('specialities/create/', AddSpecialityView.as_view(), name='createSpecialities'),
    path('speciality/create/', AddSpecialityView.as_view(), name='createSpecialityLegacy'),
]