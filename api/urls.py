from django.urls import path

from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from accounts.views import RegisterView
from organizations.views import SupplierListView
from links.views import CreateLinkRequestView, ApproveLinkView
from catalog.views import ProductCreateView, ProductListView
from orders.views import OrderCreateView, CreateComplaintView, EscalateComplaintView, ResolveComplaintView
from chat.views import OrderChatView

urlpatterns = [
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/register/', RegisterView.as_view()),

    path('suppliers/', SupplierListView.as_view()),

    path('links/request/', CreateLinkRequestView.as_view()),
    path('links/<int:link_id>/approve/', ApproveLinkView.as_view()),

    path('products/create/', ProductCreateView.as_view()),
    path('products/<int:supplier_id>/', ProductListView.as_view()),

    path('orders/create/', OrderCreateView.as_view()),
    path('orders/<int:order_id>/chat/', OrderChatView.as_view()),

    path('orders/<int:order_id>/complaints/', CreateComplaintView.as_view()),
    path('complaints/<int:complaint_id>/escalate/', EscalateComplaintView.as_view()),
    path('complaints/<int:complaint_id>/resolve/', ResolveComplaintView.as_view()),
]