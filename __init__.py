"""Cysuo model provider for Hermes Agent."""

from providers import register_provider
from providers.base import ProviderProfile


register_provider(
    ProviderProfile(
        name="cysuo",
        display_name="Cysuo (词元所)",
        description="Cysuo (词元所)",
        signup_url="https://cysuo.com/docs/userguide/apikey",
        env_vars=("CYSUO_API_KEY",),
        base_url="https://api.cysuo.com/v1",
        auth_type="api_key",
        api_mode="chat_completions",
    )
)
