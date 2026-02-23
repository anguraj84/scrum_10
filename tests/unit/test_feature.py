import unittest
from unittest.mock import MagicMock, patch
from src.features.mock_9bec27.feature import FeatureRepository, FeatureFactory

class TestFeature(unittest.TestCase):

    def setUp(self):
        self.mock_data_source = MagicMock()
        self.feature_repository = FeatureRepository(self.mock_data_source)
        self.feature_factory = FeatureFactory()

    def test_feature_creation(self):
        mock_data = {'id': 1, 'name': 'Test Feature'}
        feature = self.feature_factory.create_feature(mock_data)
        self.assertEqual(feature.id, 1)
        self.assertEqual(feature.name, 'Test Feature')

    def test_get_feature_by_id(self):
        self.mock_data_source.get_feature_by_id.return_value = {'id': 1, 'name': 'Test Feature'}
        feature = self.feature_repository.get_feature_by_id(1)
        self.assertEqual(feature.id, 1)
        self.assertEqual(feature.name, 'Test Feature')
        self.mock_data_source.get_feature_by_id.assert_called_once_with(1)

    @patch('src.features.mock_9bec27.feature.FeatureRepository.get_feature_by_id')
    def test_get_feature_by_id_not_found(self, mock_get_feature_by_id):
        mock_get_feature_by_id.return_value = None
        feature = self.feature_repository.get_feature_by_id(999)
        self.assertIsNone(feature)
        mock_get_feature_by_id.assert_called_once_with(999)

    def test_feature_update(self):
        self.mock_data_source.update_feature.return_value = True
        result = self.feature_repository.update_feature(1, {'name': 'Updated Feature'})
        self.assertTrue(result)
        self.mock_data_source.update_feature.assert_called_once_with(1, {'name': 'Updated Feature'})

    def test_feature_deletion(self):
        self.mock_data_source.delete_feature.return_value = True
        result = self.feature_repository.delete_feature(1)
        self.assertTrue(result)
        self.mock_data_source.delete_feature.assert_called_once_with(1)

if __name__ == '__main__':
    unittest.main()