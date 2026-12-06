import importlib.util
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("run_engine", Path(__file__).with_name("run-engine.py"))
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)


class EngineTests(unittest.TestCase):
    def test_no_silent_install_when_missing(self):
        with patch.object(Path, "is_file", return_value=False), patch.object(engine.subprocess, "run") as run:
            self.assertEqual(engine.main(["--version"]), 2)
            run.assert_not_called()

    def test_no_update_or_service(self):
        for args in (["self", "update"], ["serve"], ["mcp"], ["skill", "install"]):
            with patch.object(engine.subprocess, "run") as run:
                self.assertEqual(engine.main(args), 2)
                run.assert_not_called()

    def test_exit_codes_environment_and_literal_arguments(self):
        for code in (0, 1, 2, 130):
            with patch.dict(engine.os.environ, {"WEPR_SEO_ENGINE": "/tmp/engine path"}), patch.object(Path, "is_file", return_value=True), patch.object(engine.subprocess, "run", return_value=SimpleNamespace(returncode=code)) as run:
                self.assertEqual(engine.main(["audit", "https://example.com/?a=1&b=2", "--no-save"]), code)
                positional, kwargs = run.call_args
                self.assertEqual(positional[0][0], "/tmp/engine path")
                self.assertEqual(positional[0][2], "https://example.com/?a=1&b=2")
                self.assertEqual(kwargs["env"]["SEOMATOR_NO_UPDATE_CHECK"], "1")
                self.assertFalse(kwargs.get("shell", False))

    def test_doctor_allowed(self):
        with patch.object(Path, "is_file", return_value=True), patch.object(engine.subprocess, "run", return_value=SimpleNamespace(returncode=0)):
            self.assertEqual(engine.main(["self", "doctor"]), 0)


if __name__ == "__main__":
    unittest.main()
