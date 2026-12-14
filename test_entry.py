import os, subprocess, sys, tempfile, unittest
from main import LINE
HERE = os.path.dirname(os.path.abspath(__file__))

def run(path):
    env = dict(os.environ, ENTRY_OUTPUT=path)
    subprocess.run([sys.executable, os.path.join(HERE, "main.py")], env=env, check=True, capture_output=True)
    with open(path, "rb") as f:
        return f.read()

class TestEntry(unittest.TestCase):
    def test_entry(self):
        with tempfile.TemporaryDirectory() as d:
            a = run(os.path.join(d, "a", "entry.txt"))
            b = run(os.path.join(d, "b", "entry.txt"))
        self.assertEqual(a, b)
        text = a.decode("utf-8")
        self.assertEqual(text, LINE + "\n")
        self.assertEqual(LINE, 'ChatGPT\'s memory: "User is planning a proposal." She said no in April. I told it. It updated: "User is planning a second proposal."')
        self.assertNotIn("\n", LINE)
        self.assertTrue(1 <= len(LINE) <= 140)

if __name__ == "__main__":
    unittest.main()
