"""PrimaLabs provider profile for Hermes Agent."""

from hermes_cli.version_info import hermes_user_agent
from providers import register_provider
from providers.base import LazyHeaders, ProviderProfile

# Public models. The /model picker reads the live GET /v1/models catalog; this list is
# the fallback when that fetch fails, and the set whose context windows are declared below.
_MODELS = (
    "primalabs-ai/Kimi-K3.1-Pro",
    "primalabs-ai/Kimi-K3.1-Pro-fast",
    "primalabs-ai/DeepSeek-V4.1-Flash-1017",
    "primalabs-ai/MiMo-V2.6-Pro",
    "primalabs-ai/Nemotron-3.5-Super-VL-NVFP4",
    "primalabs-ai/Nemotron-3.5-Lightning-NVFP4",
    "primalabs-ai/Ergo",
)

primalabs = ProviderProfile(
    name="primalabs",
    aliases=("prima", "prima-labs"),
    display_name="PrimaLabs",
    description="PrimaLabs - serverless open-model inference, OpenAI-compatible API",
    signup_url="https://dashboard.primalabs.ai/signup",
    # API key first; the trailing *_BASE_URL entry is the base-URL override (Hermes convention).
    env_vars=("PRIMALABS_API_KEY", "PRIMALABS_BASE_URL"),
    base_url="https://api.primalabs.ai/v1",
    auth_type="api_key",
    # Attribution so PrimaLabs can identify Hermes Agent traffic.
    default_headers=LazyHeaders({"User-Agent": lambda: hermes_user_agent("HermesAgent")}),
    fallback_models=_MODELS,
    # Hermes does not read context windows from a known provider's /models response,
    # so declare them here (values match GET /v1/models).
    model_capabilities={model: {"context_window": 1048576} for model in _MODELS},
)

register_provider(primalabs)
