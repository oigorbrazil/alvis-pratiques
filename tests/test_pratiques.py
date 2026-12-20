import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

SKILL = Path(__file__).resolve().parents[1] / "skills" / "alvis-pratiques"
sys.path.insert(0, str(SKILL / "scripts"))
import agent_pratiques as ap


class PratiquesTests(unittest.TestCase):
    def test_modes(self):
        for prompt, expected in [
            ("Resuma este texto", "fast"), ("Corrija a falha na tela", "standard"),
            ("Migre o banco de dados", "rigorous"), ("Deploy em produção", "rigorous"),
            ("- um\n- dois\n- três\n- quatro", "rigorous"), ("x" * 321, "standard"),
        ]:
            with self.subTest(prompt=prompt):
                self.assertEqual(ap.select("smart", prompt), expected)
                for mode in ("fast", "rigorous"):
                    self.assertEqual(ap.select(mode, prompt), mode)

    def test_routing(self):
        cases = {
            "using-superpowers": "Como escolher as skills disponíveis?",
            "brainstorming": "Desenhe uma nova funcionalidade",
            "writing-plans": "Planeje o novo painel",
            "executing-plans": "Execute o plano aprovado",
            "test-driven-development": "Implemente o filtro",
            "systematic-debugging": "Corrija o erro 500",
            "using-git-worktrees": "Isole em uma worktree",
            "subagent-driven-development": "Execute com subagentes",
            "dispatching-parallel-agents": "Investigue em paralelo",
            "requesting-code-review": "Revise o PR",
            "receiving-code-review": "Aplique o feedback do revisor",
            "finishing-a-development-branch": "Finalize a branch",
            "verification-before-completion": "Verifique a entrega",
            "writing-skills": "Crie uma skill",
            "diagnosing-superpowers": "Diagnostique a sessão do Superpowers",
        }
        self.assertEqual(set(cases), set(ap.PROTOCOLS))
        for name, prompt in cases.items():
            with self.subTest(name=name):
                self.assertIn(name, ap.protocols("smart", prompt))
                self.assertIn(name, ap.guidance("smart", prompt))
                for mode in ("smart", "fast", "rigorous"):
                    self.assertIn(name, ap.protocols(mode, "superpowers:" + name))

    def test_minimal(self):
        for prompt in ("Oi", "Resuma este texto", "Quanto é 3 + 5?", "Traduza o título"):
            self.assertFalse(ap.protocols("smart", prompt))
            self.assertLess(len(ap.guidance("smart", prompt)), 450)
        self.assertNotIn("writing-skills", ap.protocols("smart", "Liste minhas skills"))
        self.assertNotIn("executing-plans", ap.protocols("smart", "Escreva um plano"))
        self.assertNotIn("subagent-driven-development", ap.protocols("rigorous", "Crie uma API"))

    def test_safeguards(self):
        for mode in ("fast", "smart", "rigorous"):
            rules = ap.guidance(mode, "Corrija a falha na tela de produção", private=True)
            for term in ("reproduza", "captura", "reversão"):
                self.assertIn(term, rules)
            self.assertNotIn("decisions", rules)
        self.assertNotIn("segredo123", ap.guidance("smart", "Crie uma skill segredo123"))
        self.assertIn("decisions", ap.guidance("smart", "Crie uma skill"))
        self.assertLess(len(ap.guidance("fast", "Crie um app")), len(ap.guidance("rigorous", "Crie um app")))

    def test_inventory(self):
        root = ap.library()
        self.assertEqual(root, SKILL / "references" / "superpowers")
        self.assertIn("Jesse Vincent", (root / "LICENSE").read_text(encoding="utf8"))
        self.assertEqual(set(ap.PROTOCOLS), {p.parent.name for p in root.glob("*/protocol.md")})
        for name in ap.PROTOCOLS:
            body = ap.read_protocol(name)
            self.assertIn("name: " + name, body)
            self.assertGreater(len(body), 1500)
        with self.assertRaises(ValueError):
            ap.read_protocol("../secret")

    def test_missing_library(self):
        with patch.object(ap, "library", return_value=None):
            result = ap.guidance("smart", "Corrija a falha")
            self.assertIn("reproduza", result)
            self.assertIn("indisponível", result)

    def test_cli(self):
        def run(*args):
            return subprocess.check_output([sys.executable, "-B", ap.__file__, *args], encoding="utf8")
        self.assertEqual(set(run("--list").splitlines()), set(ap.PROTOCOLS))
        self.assertIn("systematic-debugging", run("--mode", "smart", "Corrija o erro"))
        self.assertIn("name: brainstorming", run("--show", "brainstorming"))
