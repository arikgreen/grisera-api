from typing import Union

from fastapi import Response, Depends
from fastapi_utils.cbv import cbv
from fastapi_utils.inferring_router import InferringRouter

from grisera.auth.auth_bearer import JWTBearer
from grisera.helpers.hateoas import get_links
from grisera.helpers.helpers import check_dataset_permission, get_permissions
from grisera.models.not_found_model import NotFoundByIdModel
from grisera.search.search_model import SearchOut, SearchIn, SearchResultItem
from grisera.services.service import service
from grisera.services.service_factory import ServiceFactory

# router = InferringRouter(dependencies=[Depends(check_dataset_permission)])
router = InferringRouter()

@cbv(router)
class SearchRouter:
    """
    Class for routing search based requests

    Attributes:
        search_service (SearchService): Service instance for search
    """

    def __init__(self, service_factory: ServiceFactory = Depends(service.get_service_factory)):
        self.search_service = service_factory.get_search_service()
        
    @router.post("/search", tags=["search"], response_model=SearchOut)
    async def search_text(self, 
        response: Response,
        # collection: {collection: str, documents: List[int]},
        search_request: SearchIn,
        token = Depends(JWTBearer()),
    ):
        """
        Search text in given datasets and collections
        """

        user_id = token['sub']
        permissions = get_permissions(user_id)
        
        # Filtrujemy tylko te datasety, do których użytkownik ma uprawnienia
        allowed_dataset_ids = [
            str(permission["datasetId"])
            for permission in permissions
            if str(permission["datasetId"]) in map(str, search_request.dataset_ids)
        ]
        
        search_response = self.search_service.search_text_in_datasets(
            dataset_ids=allowed_dataset_ids,
            collections=search_request.collections,
            text=search_request.text,
            page=search_request.page,
            limit=search_request.limit,
        )

        search_response.links = get_links(router)
        
        return search_response
