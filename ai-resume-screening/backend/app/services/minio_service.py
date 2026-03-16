from minio import Minio
from minio.error import S3Error
import os

class MinioService:
    def __init__(self):
        self.client = Minio(
            os.getenv("MINIO_ENDPOINT", "minio:9000"),
            access_key=os.getenv("MINIO_ACCESS_KEY", "minioadmin"),
            secret_key=os.getenv("MINIO_SECRET_KEY", "minioadmin"),
            secure=False
        )
        self.bucket_name = os.getenv("MINIO_BUCKET_NAME", "resumes")
        self._ensure_bucket_exists()

    def _ensure_bucket_exists(self):
        try:
            if not self.client.bucket_exists(self.bucket_name):
                self.client.make_bucket(self.bucket_name)
        except S3Error as e:
            print(f"Error checking/creating bucket: {e}")
            raise

    def upload_file(self, object_name: str, file_data, file_size: int, content_type: str):
        try:
            self.client.put_object(
                self.bucket_name,
                object_name,
                file_data,
                file_size,
                content_type=content_type
            )
            return f"/{self.bucket_name}/{object_name}"
        except S3Error as e:
            print(f"Error uploading file: {e}")
            raise

    def get_file(self, object_name: str):
        try:
            response = self.client.get_object(self.bucket_name, object_name)
            return response.read()
        except S3Error as e:
            print(f"Error getting file: {e}")
            raise
        finally:
            response.close()
            response.release_conn()
