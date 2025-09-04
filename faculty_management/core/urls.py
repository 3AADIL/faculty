# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import (TeacherProfileViewSet, StudentProfileViewSet,
#                     ParentProfileViewSet, ClassViewSet, SubjectViewSet)
# from rest_framework_simplejwt.views import (
#     TokenObtainPairView,
#     TokenRefreshView,
# )


# router = DefaultRouter()
# router.register(r'teachers', TeacherProfileViewSet)
# router.register(r'students', StudentProfileViewSet)
# router.register(r'parents', ParentProfileViewSet)
# router.register(r'classes', ClassViewSet)
# router.register(r'subjects', SubjectViewSet)

# urlpatterns = [
#     # path('admin/', admin.site.urls),

#     # JWT auth endpoints
#     path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
#     path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

#     # Your other API routes
#     path('api/core/', include('core.urls')),
#     path('api/users/', include('users.urls')),  # if exists for user registration
# ]
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (TeacherProfileViewSet, StudentProfileViewSet,
                    ParentProfileViewSet, ClassViewSet, SubjectViewSet)

router = DefaultRouter()
router.register(r'teachers', TeacherProfileViewSet)
router.register(r'students', StudentProfileViewSet)
router.register(r'parents', ParentProfileViewSet)
router.register(r'classes', ClassViewSet)
router.register(r'subjects', SubjectViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
