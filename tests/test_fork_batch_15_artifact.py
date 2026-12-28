from pathlib import Path
import unittest

ARTIFACT = Path(__file__).resolve().parents[1] / "batches" / "BATCH-15-FORKS-277-332.md"
EXPECTED = [
    "spring-framework", "spring-petclinic", "stable-diffusion-webui",
    "startbootstrap-agency", "stimulus", "stitch-skills", "Strata", "styleguide",
    "SuiteCRM", "superpowers", "swot", "system-design-primer",
    "system-prompts-and-models-of-ai-tools", "t3code",
    "tailwind-nextjs-starter-blog", "tailwindcss", "tauri", "teams", "tenancy",
    "tensorflow", "termux-app", "termux-boot", "termux-packages", "termux-tools",
    "termux.github.io", "text-to-diagram-site", "three.js", "TileKernels",
    "traduora", "training-kit", "transformers", "TRTT-50-Projects", "TRTT-AI-Apps",
    "Trtt-frok-from-skill", "TRTT-GSTACK", "TRTT-LANGCHIAN", "TRTT-OS",
    "TRTT-README", "tunix", "tutorials", "twenty", "undici", "unsloth", "varar",
    "vscode", "vue", "vue-element-admin", "wacrm", "watchface", "websites",
    "works", "worldmonitor", "wp-erp", "XNNPACK", "You-Dont-Know-JS", "zx",
]

class ForkBatch15Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = ARTIFACT.read_text(encoding="utf-8")

    def test_exact_56_records_in_registry_order(self):
        rows = [line for line in self.text.splitlines() if line.startswith("| ") and line.split("|")[1].strip().isdigit()]
        self.assertEqual([int(line.split("|")[1].strip()) for line in rows], list(range(277, 333)))
        actual = [line.split("|")[2].split("[")[1].split("]")[0] for line in rows]
        self.assertEqual(actual, EXPECTED)
        self.assertIn("**56/56**", self.text)
        self.assertIn("**332/332**", self.text)

    def test_license_evidence_and_six_deferred(self):
        self.assertIn("**50/56**", self.text)
        self.assertIn("**6/56 DEFERRED**", self.text)
        self.assertIn("**Batch 2 DEFERRED: 6/56**", self.text)
        for name in ("termux-boot", "termux.github.io", "text-to-diagram-site", "TRTT-GSTACK", "websites", "wp-erp"):
            self.assertIn(name, self.text)

    def test_readme_and_attribution_counts(self):
        self.assertIn("**37 MATCH / 18 DIFFER / 1 UNAVAILABLE**", self.text)
        self.assertIn("**55/55 available root README.md files lack**", self.text)
        self.assertIn("supplementary", self.text)

    def test_wave_close_and_restored_cap(self):
        self.assertIn("**Final Wave 1 DEFERRED total: 41/332**", self.text)
        self.assertIn("Wave 1 is closed", self.text)
        self.assertIn("default **20 distinct records per batch**", self.text)
        self.assertIn("No next wave is authorized", self.text)

    def test_parent_privacy_and_upstream_boundary(self):
        self.assertIn("TRTT-LOOP-BOSS-CORE/pull/682", self.text)
        self.assertIn("Mother #682 remains OPEN / DRAFT / UNMERGED", self.text)
        self.assertIn("Private Wave 2 pending seeds remain untouched", self.text)
        self.assertIn("No upstream issue/PR/fix", self.text)
        self.assertIn("No source-code reuse", self.text)

if __name__ == "__main__":
    unittest.main()
