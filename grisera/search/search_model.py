from datetime import date
from typing import List, Optional, Union
from pydantic import BaseModel, Field

from grisera.models.importable_model import ImportableModel

from grisera.property.property_model import PropertyIn
from grisera.models.base_model_out import BaseModelOut


class SearchIn(ImportableModel):
    """
        Model of search to acquire from client

        Attributes:
            dataset_ids (List[Union[int, str]]): Identity of datasets
            text (Optional[str]): Text to search for
            collections (Optional[List[str]]): Collections to search in (searches all if not provided)
            page (int): Page number
            limit (int): Limit number of results on page
    """

    dataset_ids: List[Union[int, str]]
    text: str
    collections: Optional[List[str]] = None
    page: int = Field(1, ge=1, description="Numer strony")
    limit: int = Field(10, ge=1, le=100, description="Liczba wyników na stronę")


class SearchResultItem(BaseModel):
    """
        Model of single search result item

        Attributes:
            id (Union[int, str]): identity of the item
            dataset_id (Union[int, str]): identity of the dataset
            dataset_name (Optional[str]): name of the dataset
            collection (str): collection where the text was found
            snippet (str): snippet of text where the search text was found
    """

    id: Union[int, str]
    dataset_id: Union[int, str]
    dataset_name: Optional[str] = None
    collection: str
    snippet: str


class SearchOut(BaseModelOut):
    """
        Model of search result to return to client

        Attributes:
            results (List[SearchResultItem]): list of search result items
    """

    total: int = 0
    page: int = 1
    limit: int = 10
    results: List[SearchResultItem] = []
