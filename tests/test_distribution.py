import re
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/alvis-pratiques"
sys.path.insert(0, str(SKILL / "scripts"))
import agent_pratiques as ap


class DistributionTests(unittest.TestCase):
    def test_docs(self):
        guide = SKILL / "references/alvis-pratiques.md"
        for doc in (ROOT / "README.md", SKILL / "SKILL.md", guide, ap.library() / "NOTICE.md"):
            text = doc.read_text(encoding="utf8")
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if not target.startswith(("https://", "#")):
                    self.assertTrue((doc.parent / target).exists(), target)
            if doc in (ROOT / "README.md", guide):
                for name in ap.PROTOCOLS:
                    self.assertIn(f"superpowers/{name}/protocol.md", text)

    def test_app_layout(self):
        # The app imports the same module from coding/scripts, outside the standalone skill.
        with patch.object(ap, "__file__", str(ROOT / "coding/scripts/agent_pratiques.py")), \
             patch.object(Path, "home", return_value=ROOT), \
             patch.object(Path, "is_file", lambda p: ".claude" in p.parts):
            self.assertEqual(ap.library(), ROOT / ".claude/skills/alvis-pratiques/references/superpowers")

    def test_no_delegation(self):
        for mode in ("fast", "smart", "rigorous"):
            names = ap.protocols(mode, "Execute o plano sem usar subagentes em paralelo")
            self.assertIn("executing-plans", names)
            self.assertNotIn("subagent-driven-development", names)
            self.assertNotIn("dispatching-parallel-agents", names)

    def test_plan_only(self):
        for prompt in ("Crie um plano", "Faça um plano para produção"):
            names = ap.protocols("smart", prompt)
            self.assertIn("writing-plans", names)
            self.assertNotIn("executing-plans", names)
            self.assertNotIn("test-driven-development", names)

    def test_readme_examples(self):
        self.assertEqual(ap.protocols("smart", "Resuma este texto."), ())
        self.assertEqual(ap.protocols("smart", "Corrija a falha na tela de login."), (
            "systematic-debugging", "test-driven-development", "verification-before-completion"))
        self.assertIn("executing-plans", ap.protocols("smart", "Execute o plano aprovado."))
        self.assertEqual(ap.select("smart", "Migre o banco de dados em produção."), "rigorous")
