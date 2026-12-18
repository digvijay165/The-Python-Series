from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated

from .filters import PostFilter
from .models import Post
from .permissions import IsOwner
from .serializers import PostSerializer


class PostPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    max_page_size = 100


class PostViewSet(viewsets.ModelViewSet):
    """CRUD API for blog posts.

    - Authenticated users only (session/browsable-API auth).
    - A user can only see and modify their own posts (enforced both in the
      queryset and via the IsOwner object-level permission).
    - Filter by creation date, search by title/content, order by id.
    - Paginated 5 posts per page.
    """

    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated, IsOwner]
    pagination_class = PostPagination

    filterset_class = PostFilter
    search_fields = ['title', 'content']
    ordering_fields = ['id']
    ordering = ['id']

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
