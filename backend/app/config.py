import os
from pathlib import Path

EMBEDDING_MODEL_NAME = "BAAI/bge-small-zh-v1.5"

# 国内直连 huggingface.co 会超时：下载走 hf-mirror 镜像；
# 如果本地缓存里已经有模型，就直接离线加载，不再联网检查更新。
# 必须在导入任何会用到 huggingface_hub 的库之前设置：它在导入时就会把环境变量读成常量。
os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")
_hf_cache = Path(
    os.environ.get("HF_HUB_CACHE")
    or Path(os.environ.get("HF_HOME", Path.home() / ".cache" / "huggingface")) / "hub"
)
if (_hf_cache / ("models--" + EMBEDDING_MODEL_NAME.replace("/", "--"))).exists():
    os.environ.setdefault("HF_HUB_OFFLINE", "1")

from pydantic_settings import BaseSettings, SettingsConfigDict

# 后端项目的根路径
BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    DATABASE_URL: str
    JWT_SECRET_KEY: str
    JWT_EXPIRE_HOURS: int
    JWT_ALGORITHM: str = "HS256"
    LLM_API_KEY: str
    LLM_MODEL: str
    LLM_BASE_URL: str

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env", env_file_encoding="utf-8"
    )


settings = Settings()

UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100M

ALLOWED_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".gif",
    ".webp",
    ".pdf",
    ".doc",
    ".docx",
    ".xls",
    ".xlsx",
    ".zip",
}
