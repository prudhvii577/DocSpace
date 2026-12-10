import unittest
from documents.validation import validate_content, validate_title


class ValidationTests(unittest.TestCase):
    def test_supported_formatting(self):
        content = {'ops': [{'insert': 'Title'}, {'insert': '\n', 'attributes': {'header': 1}}, {'insert': 'Item', 'attributes': {'bold': True, 'italic': True, 'underline': True}}, {'insert': '\n', 'attributes': {'list': 'bullet'}}]}
        self.assertEqual(validate_content(content), content)

    def test_invalid_deltas(self):
        for value in [None, {}, {'ops': []}, {'ops': [{'insert': 'missing newline'}]}, {'ops': [{'insert': {'image': 'url'}}]}, {'ops': [{'insert': '\n', 'attributes': {'link': 'javascript:alert(1)'}}]}, {'ops': [{'insert': '\n', 'attributes': {'header': True}}]}, {'ops': [{'insert': '\x00\n'}]}]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_content(value)

    def test_size_limit(self):
        with self.assertRaises(ValueError):
            validate_content({'ops': [{'insert': 'a' * 1_048_576 + '\n'}]})

    def test_title(self):
        self.assertEqual(validate_title('  Hello  '), 'Hello')
        for title in ['', ' ', 12, 'x' * 161, '\x00']:
            with self.subTest(title=title), self.assertRaises(ValueError):
                validate_title(title)

if __name__ == '__main__':
    unittest.main()
