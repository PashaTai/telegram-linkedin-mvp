from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    telegram_bot_token: str = ""
    telegram_webhook_url: str = ""
    telegram_webhook_secret: str = ""
    telegram_allowed_ids: str = ""
    telegram_allowed_usernames: str = ""

    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_transcribe_model: str = "whisper-1"

    firecrawl_api_key: str = ""

    fal_api_key: str = ""
    fal_image_model: str = "fal-ai/gpt-image-1.5"
    fal_image_size: str = "1024x1536"
    fal_background: str = "auto"
    fal_quality: str = "high"
    fal_output_format: str = "png"

    creatomate_api_key: str = ""
    creatomate_carousel_template_id: str = ""
    creatomate_carousel_template_ids: str = ""
    creatomate_carousel_template_id_3x4: str = ""
    creatomate_carousel_template_ids_3x4: str = ""
    creatomate_simple_template_id: str = ""
    creatomate_simple_template_id_3x4: str = ""
    creatomate_webhook_url: str = ""
    creatomate_default_image_url: str = ""
    creatomate_slide1_image_url: str = ""
    creatomate_slide2_image_url: str = ""
    creatomate_slide5_image_url: str = ""

    linkedin_client_id: str = ""
    linkedin_client_secret: str = ""
    linkedin_redirect_url: str = ""
    linkedin_access_token: str = ""
    linkedin_member_urn: str = ""
    linkedin_rest_version: str = "202601"

    sqlite_path: str = "app/data.db"


settings = Settings()
