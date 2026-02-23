# src/config.py

import os

# Existing configurations
class Config:
    DEBUG = os.getenv('DEBUG', 'False').lower() in ('true', '1', 't')
    DATABASE_URI = os.getenv('DATABASE_URI', 'sqlite:///default.db')
    SECRET_KEY = os.getenv('SECRET_KEY', 'default_secret_key')

# New feature configuration for WF-DCE8001F
class FeatureWF_DCE8001FConfig:
    ENABLED = os.getenv('WF_DCE8001F_ENABLED', 'False').lower() in ('true', '1', 't')
    API_ENDPOINT = os.getenv('WF_DCE8001F_API_ENDPOINT', 'https://api.example.com/feature')
    TIMEOUT = int(os.getenv('WF_DCE8001F_TIMEOUT', '30'))

# Factory pattern to get configuration based on feature flag
class ConfigFactory:
    @staticmethod
    def get_config(feature_name):
        if feature_name == 'WF_DCE8001F' and FeatureWF_DCE8001FConfig.ENABLED:
            return FeatureWF_DCE8001FConfig
        return Config