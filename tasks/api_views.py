from rest_framework.decorators import api_view
from .models import Task
from .serializers import TaskSerializers
from rest_framework.response import Response 
from rest_framework import status
    
@api_view(['GET', 'POST'])
def task_list_api(request):
    if request.method == "GET":
        tasks =Task.objects.all()
        serializers = TaskSerializers(tasks, many=True)
        return Response(serializers.data)

    if request.method == "POST":
        serializers= TaskSerializers(data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializers.errors, status=status.HTTP_400_BAD_REQUEST)
