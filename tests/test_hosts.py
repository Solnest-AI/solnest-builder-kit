"""Exercise managed hosting connectors in a disposable kit without a live account."""
import json
import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
HOSTS = {"vercel": "https://mcp.vercel.com", "netlify": "https://mcp.netlify.com/mcp"}


@unittest.skipUnless(shutil.which("node"), "needs Node")
class TestHosting(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.kit = pathlib.Path(tmp.name)
        for f in ["kit.json", ".env.example"]:
            shutil.copy(ROOT / f, self.kit)
        shutil.copytree(ROOT / "scripts", self.kit / "scripts")
        self.env_file = self.kit / ".env"

    def node(self, script, *args, rc=0):
        result = subprocess.run(["node", f"scripts/{script}.mjs", *args],
                                cwd=self.kit, text=True, capture_output=True, timeout=15)
        self.assertEqual(result.returncode, rc, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_optional_oauth(self):
        tools = json.loads((self.kit / "kit.json").read_text())["tools"]
        self.assertEqual({t["id"] for t in tools}, {"github", "supabase", "netlify", "vercel"})
        for name, url in HOSTS.items():
            item = next(t for t in tools if t["id"] == name)
            self.assertEqual((item["kind"], item["url"]), ("oauth", url))
            self.assertIn(url, (ROOT / item["connector"]).read_text())
            self.assertIn("No keys needed", self.node("make-env", "--tools", name))
            self.assertNotIn("GITHUB_PAT=", self.env_file.read_text())
            cmd = self.node("register", name, "--dry-run")
            self.assertIn(f"mcp add --transport http {name} {url} --scope user", cmd)
            self.assertIn(f"mcp remove {name} --scope user", self.node("register", name, "--remove", "--dry-run"))
            self.assertIn(item["label"], self.node("check-connections", "--no-live"))

    def test_add_preserves_other_picks(self):
        self.env_file.write_text("KIT_TOOLS=github,retired,supabase\nGITHUB_PAT=sample-only\n")
        for name in ["vercel", "netlify", "vercel"]:
            self.assertNotIn("sample-only", self.node("make-env", "--add", name))
        saved = self.env_file.read_text()
        self.assertIn("KIT_TOOLS=github,supabase,vercel,netlify\n", saved)
        self.assertIn("GITHUB_PAT=sample-only", saved)
        for bad in [["--add", "unknown"], ["--add", ","], ["--add", "vercel", "--all"]]:
            self.node("make-env", *bad, rc=2)
            self.assertEqual(saved, self.env_file.read_text())

    def test_retired_selection_does_not_block_adding_a_host(self):
        self.env_file.write_text("KIT_TOOLS=retired\n")
        self.node("make-env", "--add", "retired", rc=2)
        self.node("make-env", "--add", "netlify")
        self.assertIn("KIT_TOOLS=netlify\n", self.env_file.read_text())
        self.assertNotIn("retired", self.env_file.read_text())
