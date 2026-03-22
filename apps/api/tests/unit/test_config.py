from app.core.config import Settings


def test_settings_split_multiple_cors_origins() -> None:
    settings = Settings(api_cors_origins="http://localhost:3000, https://app.test")

    assert settings.cors_origins == [
        "http://localhost:3000",
        "https://app.test",
    ]
