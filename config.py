import os
import boto3
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    aws_region: str = "ap-northeast-2"
    db_url: Optional[str] = None
    db_user: Optional[str] = None
    db_password: Optional[str] = None
    db_name: Optional[str] = None
    
    # SQLAlchemy connection string
    sqlalchemy_database_url: Optional[str] = None

    def load_aws_parameters(self):
        if os.getenv("SKIP_AWS_SSM") == "true":
            return

        try:
            ssm = boto3.client('ssm', region_name=self.aws_region)
            parameters = [
                '/gochang/spring.datasource.url',
                '/gochang/spring.datasource.username',
                '/gochang/spring.datasource.password'
            ]
            response = ssm.get_parameters(Names=parameters, WithDecryption=True)
            
            param_dict = {p['Name']: p['Value'] for p in response['Parameters']}
            
            jdbc_url = param_dict.get('/gochang/spring.datasource.url')
            user = param_dict.get('/gochang/spring.datasource.username')
            password = param_dict.get('/gochang/spring.datasource.password')

            if jdbc_url and user and password:
                # Convert jdbc:mysql://host:port/db to SQLAlchemy format
                # Example: jdbc:mysql://localhost:3306/gochang
                clean_url = jdbc_url.replace("jdbc:mysql://", "")
                self.sqlalchemy_database_url = f"mysql+pymysql://{user}:{password}@{clean_url}"
        except Exception as e:
            print(f"Failed to load AWS parameters: {e}")
            # Fallback to .env if loading from AWS fails
            if not self.sqlalchemy_database_url:
                self.sqlalchemy_database_url = os.getenv("DATABASE_URL")

    class Config:
        env_file = ".env"

settings = Settings()
settings.load_aws_parameters()
