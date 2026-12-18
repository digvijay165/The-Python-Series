import django_filters

from .models import Post


class PostFilter(django_filters.FilterSet):
    """Allows filtering posts by their creation date.

    Supports an exact-date match (``?created_at=2026-09-19``) as well as
    a range (``?created_at_after=2026-09-01&created_at_before=2026-09-30``).
    """

    created_at = django_filters.DateFilter(field_name='created_at__date')
    created_at_after = django_filters.DateFilter(
        field_name='created_at', lookup_expr='date__gte'
    )
    created_at_before = django_filters.DateFilter(
        field_name='created_at', lookup_expr='date__lte'
    )

    class Meta:
        model = Post
        fields = ['created_at', 'created_at_after', 'created_at_before']
