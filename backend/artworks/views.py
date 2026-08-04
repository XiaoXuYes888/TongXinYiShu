from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Category, Artwork
from .serializers import CategorySerializer, ArtworkListSerializer, ArtworkDetailSerializer


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    search_fields = ['name']


class ArtworkViewSet(viewsets.ModelViewSet):
    queryset = Artwork.objects.select_related('category').all()
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'status', 'artist_age']
    search_fields = ['title', 'artist_name', 'description']
    ordering_fields = ['created_at', 'likes', 'views']

    def get_serializer_class(self):
        if self.action == 'list':
            return ArtworkListSerializer
        return ArtworkDetailSerializer
