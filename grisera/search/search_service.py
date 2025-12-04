from typing import List, Union

from grisera.search.search_model import SearchResultItem, SearchOut, SearchIn


class SearchService:
    """
    Abstract class to handle logic of search requests

    """

    def search_text_in_datasets(self, dataset_ids: List[Union[int, str]], text: str, areas: List[str], limit: int = 10, offset: int = 0):
        """
        Search text in given datasets

        Args:
            dataset_ids (List[Union[int, str]]): identity of datasets
            text (str): text to search for
            areas (List[str]): areas to search in
            limit (int): limit number of results
            offset (int): offset of results

        Returns:
            Result of request as list of search results
        """
        raise Exception("search_text_in_datasets not implemented yet")

    