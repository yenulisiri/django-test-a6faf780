from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer

class CalculationAPIView(APIView):
    """
    API view for performing calculations.
    """
    def post(self, request):
        """
        Perform a calculation.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """
        List all calculations.
        """
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)

class CalculationDetailAPIView(APIView):
    """
    API view for retrieving, updating, and deleting a single calculation.
    """
    def get_object(self, pk):
        """
        Helper method to get a Calculation object.
        """
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)

    def get(self, request, pk):
        """
        Retrieve a single calculation.
        """
        calculation = self.get_object(pk)
        if isinstance(calculation, Response):
            return calculation
        serializer = CalculationSerializer(calculation)
        return Response(serializer.data)

    def put(self, request, pk):
        """
        Update a single calculation.
        """
        calculation = self.get_object(pk)
        if isinstance(calculation, Response):
            return calculation
        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """
        Delete a single calculation.
        """
        calculation = self.get_object(pk)
        if isinstance(calculation, Response):
            return calculation
        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)