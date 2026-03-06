from rest_framework import permissions

class IsInstructorOrReadOnly(permissions.BasePermission):
    """
    Regla estricta: Cualquiera puede ver el curso (Leer), 
    pero solo el Profesor dueño puede editarlo o borrarlo.
    """
    def has_object_permission(self, request, view, obj):
        # 1. Si la persona solo quiere VER el curso (métodos seguros como GET), lo dejamos pasar.
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # 2. Si quiere EDITAR o BORRAR (PUT, PATCH, DELETE), comparamos su DNI:
        # ¿El usuario que está intentando esto es el mismo que está guardado como 'instructor'?
        return obj.instructor == request.user