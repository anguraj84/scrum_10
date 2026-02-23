import os
from src.config import settings
from src.features.mock_9d33a9 import MockFeature

def main():
    # Initialize the feature
    mock_feature = MockFeature()
    
    # Use the feature
    result = mock_feature.execute()
    print(f"Feature executed with result: {result}")

if __name__ == "__main__":
    main()