import sys
from src.config import Config
from src.features.wf_dce8001f.feature_implementation import FeatureImplementation

def main():
    config = Config()
    feature = FeatureImplementation(config)
    result = feature.execute()
    print(f"Feature Execution Result: {result}")

if __name__ == "__main__":
    sys.exit(main())