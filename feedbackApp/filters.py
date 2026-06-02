import django_filters
from .models import Feedback


class CustomFilters(django_filters.FilterSet):
    department = django_filters.CharFilter(field_name="department",lookup_expr='iexact')
    id = django_filters.RangeFilter(field_name="id")
    message = django_filters.CharFilter(field_name="message",lookup_expr="icontains")
    class Meta:
        model = Feedback
        fields = ["department","id"]


