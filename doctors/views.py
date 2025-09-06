from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Doctor, PatientDoctorMapping
from .serializers import DoctorSerializer, PatientDoctorMappingSerializer, MappingCreateSerializer
from users.permissions import IsAdminUserOrReadOnly

class DoctorViewSet(viewsets.ModelViewSet):
    serializer_class = DoctorSerializer
    permission_classes = [IsAdminUserOrReadOnly]
    
    def get_queryset(self):
        return Doctor.objects.all()
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Doctor created successfully',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'message': 'Doctors retrieved successfully',
            'data': serializer.data,
            'count': queryset.count()
        })
    
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            'message': 'Doctor retrieved successfully',
            'data': serializer.data
        })
    
    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Doctor updated successfully',
                'data': serializer.data
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return Response({
            'message': 'Doctor deleted successfully'
        }, status=status.HTTP_200_OK)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_mapping(request):
    serializer = MappingCreateSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        mapping = serializer.save()
        response_serializer = PatientDoctorMappingSerializer(mapping)
        return Response({
            'message': 'Doctor assigned to patient successfully',
            'data': response_serializer.data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_mappings(request):
    mappings = PatientDoctorMapping.objects.all()
    serializer = PatientDoctorMappingSerializer(mappings, many=True)
    return Response({
        'message': 'Mappings retrieved successfully',
        'data': serializer.data,
        'count': mappings.count()
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_patient_doctors(request, patient_id):
    mappings = PatientDoctorMapping.objects.filter(patient_id=patient_id)
    serializer = PatientDoctorMappingSerializer(mappings, many=True)
    return Response({
        'message': 'Patient doctors retrieved successfully',
        'data': serializer.data,
        'count': mappings.count()
    })

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_mapping(request, mapping_id):
    try:
        mapping = PatientDoctorMapping.objects.get(id=mapping_id)
        mapping.delete()
        return Response({
            'message': 'Doctor removed from patient successfully'
        }, status=status.HTTP_200_OK)
    except PatientDoctorMapping.DoesNotExist:
        return Response({
            'error': 'Mapping not found'
        }, status=status.HTTP_404_NOT_FOUND)
