"""Pure in-memory tests. No Git commands or filesystem fixtures."""
import unittest
from resolve_conflicts import ConflictError, parse, resolve, plan_token


class ConflictTests(unittest.TestCase):
    def test_diff3_and_mixed_choices(self):
        text = ("prefix\r\n<<<<<<< HEAD\r\nours\r\n||||||| base\r\nold\r\n"
                "=======\r\ntheirs\r\n>>>>>>> branch\r\n"
                "<<<<<<< HEAD\nA\n=======\nB\n>>>>>>> branch\n")
        self.assertEqual(len(parse(text)[1]), 2)
        self.assertEqual(resolve(text, ["head", "theirs"]), "prefix\r\nours\r\nB\n")

    def test_choices(self):
        text = "<<<<<<< HEAD\na\n=======\nb\n>>>>>>> branch\n"
        self.assertEqual(resolve(text, "both"), "a\n\nb\n")
        self.assertEqual(resolve(text, "none"), "")
        with self.assertRaises(ConflictError):
            resolve(text, [])
        with self.assertRaises(ConflictError):
            resolve(text, "unknown")

    def test_malformed(self):
        for text in ("<<<<<<< HEAD\na\n", "=======\n", ">>>>>>> x\n",
                     "<<<<<<< a\n<<<<<<< b\n=======\n>>>>>>> c\n",
                     "<<<<<<< a\n=======\n||||||| base\n>>>>>>> c\n",
                     "<<<<<<< a\n>>>>>>> c\n", "======= bad\n"):
            with self.subTest(text=text), self.assertRaises(ConflictError):
                parse(text)

    def test_token_binds_path_and_bytes(self):
        first = [("a", None, b"before", b"after")]
        self.assertNotEqual(plan_token('repo', first), plan_token("repo", [("b", None, b"before", b"after")]))
        self.assertNotEqual(plan_token('repo', first), plan_token("repo", [("a", None, b"changed", b"after")]))


if __name__ == "__main__":
    unittest.main()
