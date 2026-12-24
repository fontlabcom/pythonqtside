# this_file: tests_docs/test_site.py
"""Check the actual generated payload, routes and public source boundaries."""

import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "docs"
PREFIX = "/pythonqtside/"
PAGES = [
    "index.html",
    "installation/index.html",
    "pythonqt-compatibility/index.html",
    "development-and-limits/index.html",
    "licence/index.html",
]


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.tags = []
        self.ids = set()
        self.links = []
        self.text = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for name in ("href", "src"):
            if name in attrs:
                self.links.append(attrs[name])

    def handle_data(self, data):
        self.text.append(data)


class SiteTests(unittest.TestCase):
    def test_all_generated_internal_links_and_fragments_resolve(self):
        for path in SITE.rglob("*.html"):
            for link in Page(path.read_text()).links:
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                target = unquote(url.path)
                if target.startswith("/"):
                    self.assertTrue(target.startswith(PREFIX), (path, link))
                    dest = SITE / target.removeprefix(PREFIX)
                else:
                    dest = path.parent / target if target else path
                if dest.is_dir():
                    dest = dest / "index.html"
                self.assertTrue(dest.is_file(), (path, link, dest))
                self.assertTrue(dest.resolve().is_relative_to(SITE.resolve()), link)
                if url.fragment and dest.suffix == ".html":
                    self.assertIn(
                        unquote(url.fragment), Page(dest.read_text()).ids, (path, link)
                    )

    def test_pages_have_light_menu_footer_local_search_and_correct_canonical(self):
        for route in PAGES:
            page = Page((SITE / route).read_text())
            with self.subTest(route=route):
                self.assertEqual(
                    [
                        attrs.get("mode")
                        for tag, attrs in page.tags
                        if tag == "fontlab-menu"
                    ],
                    ["light"],
                )
                self.assertEqual(
                    [
                        attrs.get("mode")
                        for tag, attrs in page.tags
                        if tag == "fontlab-footer"
                    ],
                    ["light"],
                )
                self.assertEqual(
                    [
                        attrs.get("data-md-color-scheme")
                        for tag, attrs in page.tags
                        if tag == "body"
                    ],
                    ["default"],
                )
                search = [
                    attrs
                    for tag, attrs in page.tags
                    if attrs.get("data-md-component") == "search-query"
                ]
                self.assertEqual(len(search), 1)
                self.assertFalse(
                    any(
                        attrs.get("data-md-component") == "palette"
                        for _, attrs in page.tags
                    )
                )
                canonical = [
                    attrs["href"]
                    for tag, attrs in page.tags
                    if attrs.get("rel") == "canonical"
                ]
                self.assertEqual(
                    canonical,
                    [
                        "https://fontlabcom.github.io/pythonqtside/"
                        + route.removesuffix("index.html")
                    ],
                )

    def test_search_indexes_every_authored_page(self):
        search = json.loads((SITE / "search/search_index.json").read_text())
        locations = {row["location"].split("#")[0] for row in search["docs"]}
        self.assertEqual(
            locations,
            {
                "",
                "pythonqt-compatibility/",
                "development-and-limits/",
                "licence/",
                "installation/",
            },
        )
        text = " ".join(row["text"] for row in search["docs"])
        for term in ("QFileDialog", "run_app", "QtWidgets"):
            self.assertIn(term, text)

    def test_attribution_downloads_are_exact_and_no_private_payload_is_published(self):
        for name in ("LICENSE", "NOTICE"):
            self.assertEqual(
                (ROOT / name).read_bytes(), (SITE / "assets" / name).read_bytes()
            )
        self.assertTrue((SITE / ".nojekyll").is_file())
        private_markers = (
            b"/Users/",
            b"/Volumes/",
            b"/private/",
            b"ghp_",
            b"github_pat_",
            b"-----BEGIN PRIVATE KEY-----",
        )
        sources = [
            path.read_bytes()
            for folder in ("src", "Scripts", "glyphs", "examples")
            if (ROOT / folder).is_dir()
            for path in (ROOT / folder).rglob("*.py")
        ]
        for path in SITE.rglob("*"):
            if path.is_file():
                self.assertNotIn(".DS_Store", path.parts)
                self.assertNotIn(path.suffix, (".py", ".pyi", ".vfpy", ".whl", ".zip"))
                payload = path.read_bytes()
                for marker in private_markers:
                    self.assertFalse(marker in payload, (path, marker))
                for source in sources:
                    if len(source) > 80:
                        self.assertFalse(source in payload, path)

    def test_workflow_builds_every_main_push_and_requalifies_immutable_output(self):
        workflow = yaml.safe_load((ROOT / ".github/workflows/docs.yml").read_text())
        events = workflow.get("on", workflow.get(True))
        self.assertEqual(events["push"], {"branches": ["main"]})
        self.assertNotIn("concurrency", workflow)
        build = workflow["jobs"]["build"]
        verify = workflow["jobs"]["qualify-generated-output"]
        self.assertNotIn("concurrency", build)
        self.assertEqual(verify["needs"], "build")
        self.assertEqual(build["outputs"]["epoch"], "${{ steps.epoch.outputs.value }}")
        for job, epoch in (
            (build, "${{ steps.epoch.outputs.value }}"),
            (verify, "${{ needs.build.outputs.epoch }}"),
        ):
            build_step = next(
                s for s in job["steps"] if s.get("run") == "sh src_docs/build.sh"
            )
            self.assertEqual(build_step["env"]["SOURCE_DATE_EPOCH"], epoch)
        self.assertEqual(
            verify["steps"][0]["with"]["ref"], "${{ needs.build.outputs.sha }}"
        )
        self.assertEqual(verify["permissions"], {"contents": "read"})
        for job in (build, verify):
            runs = "\n".join(step.get("run", "") for step in job["steps"])
            self.assertIn("sh src_docs/build.sh", runs)
            self.assertIn("--require-hashes -r src_docs/requirements.txt", runs)
        self.assertIn(
            "git diff --exit-code HEAD -- docs",
            "\n".join(s.get("run", "") for s in verify["steps"]),
        )
        self.assertIn(
            "git ls-files --others -- docs",
            "\n".join(s.get("run", "") for s in verify["steps"]),
        )
        self.assertFalse(any("publish.sh" in s.get("run", "") for s in verify["steps"]))

    def test_private_pages_hold_removes_automatic_request_and_permission(self):
        workflow = yaml.safe_load((ROOT / ".github/workflows/docs.yml").read_text())
        self.assertNotIn("pages", workflow["permissions"])
        for name, job in workflow["jobs"].items():
            with self.subTest(job=name):
                self.assertNotIn("pages", job["permissions"])
                commands = "\n".join(step.get("run", "") for step in job["steps"])
                self.assertNotIn("request-pages.sh", commands)
                self.assertNotIn("/pages/builds", commands)

    def test_complete_normative_readme_contract_and_catalogue_are_preserved(self):
        def canonical(text):
            text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
            text = text.replace("`", "")
            return re.sub(r"\s+", " ", text).strip()

        readme = (ROOT / "README.md").read_text()
        body = readme.split("# Pythonqtside\n", 1)[1]
        authored = "\n".join(
            path.read_text() for path in (ROOT / "src_docs/md").glob("*.md")
        )
        combined = canonical(authored)
        for section in re.split(r"(?m)^(?=## )", body):
            if section.strip():
                self.assertIn(
                    canonical(section),
                    combined,
                    "Complete normative README section must survive",
                )
        import hashlib

        guide = (
            (ROOT / "src_docs/md/pythonqt-compatibility.md")
            .read_bytes()
            .split(b"---\n", 2)[-1]
        )
        self.assertEqual(
            hashlib.sha256(guide).hexdigest(),
            "84417b9623ce49792861f4dbba79695145c78a4a7dbf1e9502206816d6668821",
        )
        self.assertFalse((SITE / "superpowers").exists())
        self.assertNotIn(
            "Embedded app runner implementation slice",
            (SITE / "search/search_index.json").read_text(),
        )
