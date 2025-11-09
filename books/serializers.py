from rest_framework import serializers
from rest_framework.validators import ValidationError

from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model=Book
        fields=('id','title','subtitle','author','isbn','price',)

    def validate(self, data):
        title=data.get('title', None)
        author=data.get('author', None)

        if not title.isalpha():
            raise ValidationError(
                {
                    'status':False,
                    'message':'Kitobni sarlavhasi harflardan iborat bolishi kerak'
                }
            )
        
        if Book.objects.filter(title=title, author=author).exists():
            raise ValidationError(
                {
                    'status':False,
                    'message':'Kitob sarlavhasi va muallifi bir xil bolgan kitob oldin saqlangan, bir xil nom bilan qaytadan yuklay olmaysiz.'
                }
            )
        return super().validate(data)
    
    def validate_price(self, price):
        if price < 0:
            raise ValidationError(
                {
                    'status':False,
                    'message':'Kitobning narxi togri kiritilmagan.'
                }
            )
        return price