"""URLs to run the tests."""
from django.urls import include, re_path
from django.contrib import admin
from django.views.generic import ListView
from ..models import Review

admin.autodiscover()

urlpatterns = [
    re_path(
        r'^review-listing/',
        ListView.as_view(model=Review),
        name='review_list'),
    re_path(r'^admin/', admin.site.urls),
    re_path(r'^review/', include('review.urls')),
]
