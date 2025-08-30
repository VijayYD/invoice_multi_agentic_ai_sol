from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    tz: str = "Asia/Kolkata"
    invoice_time_hhmm: str = "0900"

    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str = "vv24ju@gmail.com"
    smtp_password: str = "omnr zrqp vknn jjbp"
    smtp_sender: str = "vv24ju@gmail.com"
    recipients: list[str] = ["vijayvittal.yd@gmail.com"]

settings = Settings()
