import json
from rest_framework import serializers
from .models import Order


class OrderSerializer(serializers.ModelSerializer):
    # _id alias — OrderPage.jsx renders order._id
    _id = serializers.IntegerField(source='id', read_only=True)

    # Accept nested address object from the frontend
    address = serializers.DictField(write_only=True, required=False)

    # Frontend sends productIds as a list
    productIds = serializers.ListField(
        child=serializers.CharField(), write_only=True, required=False
    )

    # Frontend sends totalPrice, reads totalPrice
    totalPrice = serializers.DecimalField(
        source='total_price', max_digits=10, decimal_places=2, required=False
    )

    class Meta:
        model = Order
        fields = [
            'id', '_id',
            'name', 'email', 'phone',
            'address',
            'address_city', 'address_country', 'address_state', 'address_zipcode',
            'productIds',
            'product_ids',
            'totalPrice',
            'total_price',
            'status', 'created_at',
        ]
        read_only_fields = [
            'id', '_id',
            'address_city', 'address_country', 'address_state', 'address_zipcode',
            'product_ids', 'total_price', 'created_at',
        ]

    def create(self, validated_data):
        address = validated_data.pop('address', {})
        product_ids = validated_data.pop('productIds', [])

        order = Order.objects.create(
            name=validated_data.get('name', ''),
            email=validated_data.get('email', ''),
            phone=validated_data.get('phone', ''),
            address_city=address.get('city', ''),
            address_country=address.get('country', ''),
            address_state=address.get('state', ''),
            address_zipcode=address.get('zipcode', ''),
            product_ids=json.dumps(product_ids),
            total_price=validated_data.get('total_price', 0),
        )
        return order

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        # Always return address as nested object (OrderPage.jsx reads order.address.city etc.)
        rep['address'] = {
            'city': instance.address_city,
            'country': instance.address_country,
            'state': instance.address_state,
            'zipcode': instance.address_zipcode,
        }
        # Always return productIds as a list (OrderPage.jsx maps over order.productIds)
        try:
            rep['productIds'] = json.loads(instance.product_ids)
        except Exception:
            rep['productIds'] = []
        # Ensure totalPrice is present on read (OrderPage.jsx reads order.totalPrice)
        rep['totalPrice'] = str(instance.total_price)
        return rep
