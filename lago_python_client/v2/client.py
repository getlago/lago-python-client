"""Client configuration for API v2."""

from typing import Optional
from urllib.parse import urljoin

from lago_python_client.services.rate_limit import RateLimitCallback, RateLimitRetryConfig

OPENAPI_REVISION = "da58e617cebd16c790cca833e5cf697eaa36a08a"


class Client:
    BASE_URL = "https://api.getlago.com/"
    API_PATH = "api/v2/"

    def __init__(
        self,
        api_key: str = "",
        api_url: str = "",
        max_retries: int = 3,
        retry_on_rate_limit: bool = True,
        on_rate_limit_info: Optional[RateLimitCallback] = None,
    ):
        self.api_key = api_key
        self.api_url = api_url
        self.rate_limit_retry_config = RateLimitRetryConfig(
            max_retries=max_retries, retry_on_rate_limit=retry_on_rate_limit, on_rate_limit_info=on_rate_limit_info
        )

    @property
    def base_api_url(self) -> str:
        return urljoin(self.api_url or self.BASE_URL, self.API_PATH)
