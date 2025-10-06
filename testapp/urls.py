# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import VerificationViewSet
from graphene_django.views import GraphQLView
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from django.views.decorators.csrf import csrf_exempt
from .schema import test_schema

router = DefaultRouter()
router.register(r'verifications', VerificationViewSet, basename='verification')
 
schema_view = get_schema_view(
    openapi.Info(
        title="Medical API",
        default_version='v1',
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path("graphql/", csrf_exempt(GraphQLView.as_view(schema=test_schema , graphiql=True))),
    
# 
# we add bellow in graphql to get requied data
#   
# query {
#   allVerifications {
#     id
#     status
#     appointment {
#       id
#       date
#       patient {
#         name
#       }
#     }
#   }
# }

# when we use pagination
# query {
#   allVerifications(first: 5, after: "") {
#     pageInfo {
#       hasNextPage
#       endCursor
#     }
#     edges {
#       node {
#         id
#         status
#         appointment {
#           date
#           patient {
#             name
#           }
#         }
#       }
#     }
#   }
# }





    path("api/", include(router.urls)),
    path("swagger/", schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
]
