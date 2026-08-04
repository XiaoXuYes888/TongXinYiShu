from rest_framework import serializers
from .models import Category, Artwork


class CategorySerializer(serializers.ModelSerializer):
    artwork_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'artwork_count', 'created_at']

    def get_artwork_count(self, obj):
        return obj.artwork_set.filter(status='published').count()


class ArtworkListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True, default='')

    class Meta:
        model = Artwork
        fields = [
            'id', 'title', 'artist_name', 'artist_age',
            'image', 'category_name', 'status',
            'likes', 'views', 'created_at'
        ]


class ArtworkDetailSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True, default='')

    class Meta:
        model = Artwork
        fields = '__all__'
