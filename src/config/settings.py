# src/config/settings.py

import os

# Existing configurations
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///default.db')
DEBUG = os.getenv('DEBUG', 'False') == 'True'
SECRET_KEY = os.getenv('SECRET_KEY', 'default_secret_key')
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', 'localhost').split(',')

# New feature configuration for mock_9d33a9
MOCK_9D33A9_ENABLED = os.getenv('MOCK_9D33A9_ENABLED', 'False') == 'True'
MOCK_9D33A9_API_KEY = os.getenv('MOCK_9D33A9_API_KEY', 'default_api_key')
MOCK_9D33A9_ENDPOINT = os.getenv('MOCK_9D33A9_ENDPOINT', 'https://api.mock9d33a9.com')

# Ensure all configurations are logged for debugging purposes
if DEBUG:
    print(f"Database URL: {DATABASE_URL}")
    print(f"Debug Mode: {DEBUG}")
    print(f"Secret Key: {SECRET_KEY}")
    print(f"Allowed Hosts: {ALLOWED_HOSTS}")
    print(f"Mock 9D33A9 Enabled: {MOCK_9D33A9_ENABLED}")
    print(f"Mock 9D33A9 API Key: {MOCK_9D33A9_API_KEY}")
    print(f"Mock 9D33A9 Endpoint: {MOCK_9D33A9_ENDPOINT}")