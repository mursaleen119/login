from rest_framework import serializers  
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['email'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user
    
    def update(self, instance, validated_data):
        instance.first_name = validated_data.get('first_name', instance.first_name)
        instance.last_name = validated_data.get('last_name', instance.last_name)
        instance.email = validated_data.get('email', instance.email)
        password = validated_data.get('password', None)
        if password:
            instance.set_password(password)
        instance.save()
        return instance
             
        
class userregistrationserializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user    

class userloginserializer(serializers.ModelSerializer):  
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = User
        fields = ['email', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }
    def validate(self, data):
        email = data.get('email', None)
        password = data.get('password', None)
        user = User.objects.filter(email=email).first()
        if user is None:
            raise serializers.ValidationError('User with this email does not exist.')
        if not user.check_password(password):
            raise serializers.ValidationError('Incorrect password.')
        data['user'] = user
        return data
    
class usergetserializer(serializers.ModelSerializer):
      class Meta:
          model = User
          fields = ['first_name', 'last_name', 'email']
          
          def validate(self, data):
              email = data.get('email', None)
              user = User.objects.filter(email=email).first()
              if user is None:
                  raise serializers.ValidationError('User with this email does not exist.')
              data['user'] = user
              return data
          
          
class userdeleteserializer(serializers.ModelSerializer):
      class Meta:
          model = User
          fields = ['email']
          
          def validate(self, data):
              email = data.get('email', None)
              user = User.objects.filter(email=email).first()
              if user is None:
                  raise serializers.ValidationError('User with this email does not exist.')
              data['user'] = user
              return data
          
class useractivateserializer(serializers.ModelSerializer):
      class Meta:
          model = User
          fields = ['email']
          
          def validate(self, data):
              email = data.get('email', None)
              user = User.objects.filter(email=email).first()
              if user is None:
                  raise serializers.ValidationError('User with this email does not exist.')
              data['user'] = user
              return data
          
class userdeactivateserializer(serializers.ModelSerializer):
        class Meta:
            model = User
            fields = ['email']
            
            def validate(self, data):
                email = data.get('email', None)
                user = User.objects.filter(email=email).first()
                if user is None:
                    raise serializers.ValidationError('User with this email does not exist.')
                data['user'] = user
                return data
            
                                
    
     