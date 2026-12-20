"""Integration tests for the bundled helpers, entirely in a disposable Git repo."""
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

LIB = Path(__file__).resolve().parents[1] / "skills/alvis-pratiques/references/superpowers"
BASH = shutil.which("bash")
if Path("C:/Program Files/Git/bin/bash.exe").exists():
    BASH = "C:/Program Files/Git/bin/bash.exe"


class HelperTests(unittest.TestCase):
    @unittest.skipUnless(BASH and shutil.which("git"), "Requires Bash and Git")
    def test_plan_execution_and_review(self):
        with tempfile.TemporaryDirectory(prefix="pratiques test ") as tmp:
            def run(*args, ok=True):
                result = subprocess.run(args, cwd=tmp, capture_output=True, encoding="utf8", timeout=30)
                if ok:
                    self.assertEqual(result.returncode, 0, result.stderr)
                else:
                    self.assertNotEqual(result.returncode, 0)
                return result.stdout

            def commit(message):
                run("git", "-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                    "-c", "commit.gpgsign=false", "commit", "-m", message)

            execution = LIB / "executing-plans/scripts"
            sdd = LIB / "subagent-driven-development/scripts"
            run("git", "init", "-q")
            plan = "example.md"
            Path(tmp, plan).write_text("# Plan\n\n### Task 1: First\n\nalpha\n\n### Task 2: Second\n\nbeta\n")
            run("git", "add", plan)
            commit("plan")
            base = run("git", "rev-parse", "HEAD").strip()
            started = run(BASH, (execution / "task-start").as_posix(), plan, "1")
            self.assertIn(base, started)
            work = Path(tmp, ".superpowers/sdd/example")
            brief = (work / "task-1-brief.md").read_text(encoding="utf8")
            self.assertIn("alpha", brief)
            self.assertNotIn("beta", brief)
            done = (BASH, (execution / "task-done").as_posix(), plan, "1", base, "--")
            run(*done, "false", ok=False)
            self.assertFalse((work / "progress.md").exists())
            Path(tmp, "result.txt").write_text("implemented\n")
            run("git", "add", "result.txt")
            commit("implementation")
            run(*done, "true")
            self.assertIn(base[:7], (work / "progress.md").read_text(encoding="utf8"))
            run(BASH, (sdd / "review-package").as_posix(), plan, base, "HEAD", "review.diff")
            self.assertIn("+implemented", Path(tmp, "review.diff").read_text(encoding="utf8"))

    @unittest.skipUnless(shutil.which("node"), "Requires Node.js")
    def test_visual_companion(self):
        scripts = LIB / "brainstorming/scripts"
        for script in (scripts / "helper.js", scripts / "server.cjs", LIB / "writing-skills/render-graphs.js"):
            subprocess.run(["node", "--check", script], check=True)
        # RFC 6455 handshake example. Importing the module does not open a port.
        subprocess.run(["node", "-e", """
            const assert = require('node:assert/strict');
            const server = require('./server.cjs');
            assert.equal(server.computeAcceptKey('dGhlIHNhbXBsZSBub25jZQ=='), 's3pPLMBiTxaQ9kYGzzhZRbK+xOo=');
            assert.deepEqual([...server.encodeFrame(1, Buffer.from('hi'))], [129, 2, 104, 105]);
        """], cwd=scripts, check=True)
