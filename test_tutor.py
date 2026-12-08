import unittest
from tutor import Tutor, detect_mode, MODES
from evaluate import CASES
class FakeBackend:
    def generate(self, messages):
        self.messages = messages
        return 'Test response', 12, 3
class Tests(unittest.TestCase):
    def setUp(self): self.backend = FakeBackend(); self.tutor = Tutor(self.backend)
    def test_routing(self):
        for mode, question, _ in CASES:
            with self.subTest(mode=mode): self.assertEqual(detect_mode(question), mode)
    def test_all_modes(self):
        for mode in MODES:
            with self.subTest(mode=mode):
                r = self.tutor.ask('Test question', mode)
                self.assertIn(MODES[mode], self.backend.messages[0]['content'])
                self.assertEqual((r.mode,r.input_tokens,r.output_tokens),(mode,12,3))
    def test_memory(self):
        self.tutor.ask('Give me an exercise','exercise')
        self.tutor.ask('My answer is 3','feedback')
        self.assertIn('Previous exercise:', self.backend.messages[-1]['content'])
        self.assertIn('Test response', self.backend.messages[-1]['content'])
        self.tutor.reset(); self.assertEqual(self.tutor.history, []); self.assertEqual(self.tutor.last_exercise,'')
    def test_empty(self):
        with self.assertRaises(ValueError): self.tutor.ask(' ')
    def test_invalid_mode(self):
        with self.assertRaises(ValueError): self.tutor.ask('hello','bad')
    def test_history_limit(self):
        for i in range(5): self.tutor.ask(str(i))
        self.assertEqual(len(self.tutor.history),6)
if __name__ == '__main__': unittest.main()
