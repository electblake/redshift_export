from rclone_python import rclone
import os
from pathlib import Path

S3_STORAGE_PATH = "s3storage:"
GCLOUD_STORAGE_PATH = "gcloud:"


def main() -> None:
    rclone.set_config_file(str(Path.home() / ".config" / "rclone" / "rclone.conf"))
    rclone.move(S3_STORAGE_PATH, GCLOUD_STORAGE_PATH, show_progress=True)


if __name__ == "__main__":
    main()
