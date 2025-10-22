from rest_framework import serializers
from book.models import Book
from users.serializers import MainUserSerializer
import jdatetime


class BookListSerializer(serializers.ModelSerializer):
    publish_date = serializers.SerializerMethodField()


    def get_publish_date(self, obj):
        if obj.publish_date:
            jalali_date = jdatetime.date.fromgregorian(date=obj.publish_date)
            return jalali_date.strftime("%Y/%m/%d")
        return None


    class Meta:
        model = Book
        fields = ['id', 'name', 'publish_date']



class BookDetailSerializer(serializers.ModelSerializer):
    #author = MainUserSerializer(read_only=True)
    publish_date = serializers.SerializerMethodField()



    def get_publish_date(self, obj):
        if obj.publish_date:
            jalali_date = jdatetime.date.fromgregorian(date=obj.publish_date)
            return jalali_date.strftime("%Y/%m/%d")
        return None


    class Meta:
        model = Book
        #fields = ['id', 'name', 'pages', 'price', 'genre', 'score', 'author', 'publish_date']
        fields = ['id', 'name', 'pages', 'price', 'genre', 'score', 'publish_date']





