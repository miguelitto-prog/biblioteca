from rest_framework.routers import SimpleRouter
from .views import EmprestimoViewSet

router = SimpleRouter()
router.register(r'emprestimos', EmprestimoViewSet)
urlpatterns = router.urls
