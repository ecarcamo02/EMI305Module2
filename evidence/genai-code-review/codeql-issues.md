# Issues de CodeQL en genai-code-review

Total issues: 4

## Top 10 issues de CodeQL (extracto)
- rule: py/unused-import | nivel: warning | archivo: tests/test_helpers.py
  - línea: 3
  - mensaje: Import of 'logging' is not used.
  - snippet:
    1: import unittest
    2: from unittest.mock import patch
    3: import logging
    4: 
    5: from utils.helpers import get_env_variable

- rule: py/unused-import | nivel: warning | archivo: tests/test_main.py
  - línea: 3
  - mensaje: Import of 'logging' is not used.
  - snippet:
    1: import unittest
    2: from unittest.mock import patch, MagicMock
    3: import logging
    4: from main import main, get_env_vars, process_files, process_patch, analyze_commit_files, analyze_patch, create_review_prompt
    5: 

- rule: py/unused-import | nivel: warning | archivo: tests/test_main.py
  - línea: 4
  - mensaje: Import of 'analyze_commit_files' is not used.
Import of 'analyze_patch' is not used.
  - snippet:
    2: from unittest.mock import patch, MagicMock
    3: import logging
    4: from main import main, get_env_vars, process_files, process_patch, analyze_commit_files, analyze_patch, create_review_prompt
    5: 
    6: class TestMainModule(unittest.TestCase):

- rule: py/imprecise-assert | nivel: warning | archivo: tests/test_openai_client.py
  - línea: 37
  - mensaje: assertTrue(a in b) cannot provide an informative message. Using assertIn(a, b) instead will give more informative messages.
  - snippet:
    35:         with self.assertRaises(Exception) as context:
    36:             self.client.generate_response("This will fail.")
    37:         self.assertTrue("API error" in str(context.exception))
    38:         
    39: if __name__ == '__main__':
