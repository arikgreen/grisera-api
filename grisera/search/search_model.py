from datetime import date
from typing import Optional, List, Union

from pydantic import BaseModel

from grisera.models.importable_model import ImportableModel

from grisera.property.property_model import PropertyIn
from grisera.models.base_model_out import BaseModelOut


class SearchIn(ImportableModel):
    """
        Model of search to acquire from client

        Attributes:
            dataset_ids (List[Union[int, str]]): identity of datasets
            text (str): text to search for
            areas (List[str]): areas to search in
            limit (Optional[int]): limit number of results
            offset (Optional[int]): offset of results
    """

    dataset_ids: List[Union[int, str]]
    text: str
    areas: List[str]
    limit: Optional[int] = 10
    offset: Optional[int] = 0


class SearchResultItem(BaseModel):
    """
        Model of single search result item

        Attributes:
            id (Union[int, str]): identity of the item
            dataset_id (Union[int, str]): identity of the dataset
            area (str): area where the text was found
            snippet (str): snippet of text where the search text was found
    """

    id: Union[int, str]
    dataset_id: Union[int, str]
    area: str
    snippet: str


class SearchOut(BaseModelOut):
    """
        Model of search result to return to client

        Attributes:
            results (List[SearchResultItem]): list of search result items
    """

    results: List[SearchResultItem]
