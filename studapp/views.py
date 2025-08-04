from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView # type: ignore
from studapp.models import Student
from studapp.serializers import StudentSerializer
from rest_framework.response import Response  # type: ignore

# Create your views here.

class StudentView(APIView):
    def get(self,request,id=None):
        if id==None:
            result=Student.objects.all()
            serializer=StudentSerializer(result,many=True)
        else:
            result=Student.objects.get(id=id)
            serializer=StudentSerializer(result)

        return Response({"Student": serializer.data})
    
    def post(self,request):
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"Student": serializer.data})
        else:
            return Response({"Error": serializer.error})
        
    def patch(self,request,id):
        result=Student.objects.get(id=id)
        serializer=StudentSerializer(result,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"Student": serializer.data})
        else:
            return Response({"Error": serializer.error})

    def delete(self,request,id):
        # result=Student.objects.get(id=id)
        result=get_object_or_404(Student,id=id)
        result.delete()
        return Response({"Student": "Record Deleted..!"})


    
    

