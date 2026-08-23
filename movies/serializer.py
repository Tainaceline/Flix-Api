from rest_framework import serializers
from movies.models import Movie

class MovieSerializer(serializers.ModelSerializer):
    rate= serializers.SerializerMethodField(read_only=True)
  
    class Meta:
        model = Movie
        fields = '__all__'
    def get_rate(self,obj):
        return obj.review.aggregate(Avg('star'))['star__avg']

    def validate_resume(self,value):
        if len(value) > 200:
            raise serializers.ValidationError('Não pode ultrapassar mais de 200 caracteres')
        return value
