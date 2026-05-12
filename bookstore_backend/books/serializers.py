from rest_framework import serializers
from .models import Book


class BookSerializer(serializers.ModelSerializer):
    _id = serializers.IntegerField(source='id', read_only=True)
    coverImage = serializers.SerializerMethodField()
    oldPrice = serializers.DecimalField(
        source='old_price', max_digits=10, decimal_places=2, required=False, allow_null=True
    )
    newPrice = serializers.DecimalField(
        source='new_price', max_digits=10, decimal_places=2
    )
    createdAt = serializers.DateTimeField(source='created_at', read_only=True)

    class Meta:
        model = Book
        fields = [
            'id', '_id',
            'title', 'description', 'category', 'trending',
            'coverImage', 'oldPrice', 'newPrice',
            'stock',
            'createdAt', 'created_at', 'updated_at',
        ]
        read_only_fields = ['id', '_id', 'createdAt', 'created_at', 'updated_at']

    def get_coverImage(self, obj):
        request = self.context.get('request')
        if obj.cover_image_file:
            if request:
                return request.build_absolute_uri(f'/media/{obj.cover_image_file}')
            return f'http://localhost:5000/media/{obj.cover_image_file}'
        return obj.cover_image

    def create(self, validated_data):
        return Book.objects.create(**validated_data)

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance