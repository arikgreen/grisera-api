from typing import List, Optional, Union

from grisera.search.search_model import SearchOut


class SearchService:
    """
    Abstract class to handle logic of search requests

    """

    def search_text_in_datasets(
        self,
        dataset_ids: List[Union[int, str]],
        collections: Optional[List[str]],
        text: Optional[str],
        page: int = 1,
        limit: int = 10,
    ) -> SearchOut:
        """
        Search text in given datasets and collections

        Args:
            dataset_ids (List[Union[int, str]]): Datasets to search in
            collections (Optional[List[str]]): Specific collections to query
            text (Optional[str]): Search query
            page (int): Page number
            limit (int): Number of items per page

        Returns:
            SearchOut: Object containing search results and pagination metadata
        """
        raise Exception("search_text_in_datasets not implemented yet")
