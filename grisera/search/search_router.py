from typing import Union

from fastapi import Response, Depends
from fastapi_utils.cbv import cbv
from fastapi_utils.inferring_router import InferringRouter

from grisera.auth.auth_bearer import JWTBearer
from grisera.search.search_model import (
    SearchOut,
    SearchIn,
    SearchResultItem,
)
from grisera.helpers.hateoas import get_links
from grisera.helpers.helpers import check_dataset_permission, get_permissions
from grisera.models.not_found_model import NotFoundByIdModel
from grisera.services.service import service
from grisera.services.service_factory import ServiceFactory

router = InferringRouter(dependencies=[Depends(check_dataset_permission)])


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
    async def search_text(self, response: Response, search_request: SearchIn, token=Depends(JWTBearer())):
        """
        Search text in given datasets
        """

        dataset_ids = []
        user_id = token['sub']
        permissions = get_permissions(user_id)
        for permission in permissions:
            if str(permission['datasetId']) in map(str, search_request.dataset_ids):
                dataset_ids.append(str(permission['datasetId']))

        search_results = self.search_service.search_text_in_datasets(
            dataset_ids=dataset_ids,
            text=search_request.text,
            areas=search_request.areas,
            limit=search_request.limit,
            offset=search_request.offset,
        )

        search_out = SearchOut(
            results=[
                SearchResultItem(
                    id=result.id,
                    dataset_id=result.dataset_id,
                    area=result.area,
                    snippet=result.snippet,
                )
                for result in search_results
            ],
            errors=None,
            links=get_links(router),
        )

        return search_out
