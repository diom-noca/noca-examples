#!/usr/bin/env python3
"""Write the GitHub Pages site from noca.yml so the FAQ schema matches the source."""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_noca() -> dict:
    text = (ROOT / "noca.yml").read_text()
    data: dict = {"topics": [], "faqs": [], "related": {"products": []}}
    current = None
    faq = None
    product = None
    section = None
    for raw in text.splitlines():
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if raw.startswith("faqs:"):
            section = "faqs"
            continue
        if raw.startswith("topics:"):
            section = "topics"
            continue
        if raw.startswith("related:"):
            section = "related"
            continue
        if section == "topics" and raw.strip().startswith("- "):
            data["topics"].append(raw.strip()[2:].strip())
            continue
        if section == "faqs" and raw.strip().startswith("- q:"):
            faq = {"q": raw.split(":", 1)[1].strip()}
            data["faqs"].append(faq)
            continue
        if section == "faqs" and raw.strip().startswith("a:") and faq is not None:
            faq["a"] = raw.split(":", 1)[1].strip()
            continue
        if section == "related" and raw.strip() == "products:":
            current = "products"
            continue
        if section == "related" and raw.strip().startswith("- name:") and current == "products":
            product = {"name": raw.split(":", 1)[1].strip()}
            data["related"]["products"].append(product)
            continue
        if section == "related" and raw.strip().startswith("url:") and product is not None and current == "products":
            product["url"] = raw.split(":", 1)[1].strip()
            continue
        if section == "related" and raw.strip() in {"solution:", "customer:", "comparison:"}:
            current = raw.strip()[:-1]
            data["related"][current] = {}
            product = None
            continue
        if section == "related" and current in {"solution", "customer", "comparison"}:
            if raw.strip().startswith("name:"):
                data["related"][current]["name"] = raw.split(":", 1)[1].strip()
            elif raw.strip().startswith("url:"):
                data["related"][current]["url"] = raw.split(":", 1)[1].strip()
            continue
        if section is None and re.match(r"^[a-z_]+:", raw):
            key, value = raw.split(":", 1)
            data[key] = value.strip()
    if len(data["faqs"]) < 5:
        raise SystemExit("noca.yml needs at least 5 FAQs")
    for key in ("solution", "customer", "comparison"):
        if "url" not in data["related"].get(key, {}):
            raise SystemExit(f"noca.yml related.{key} is missing a url")
    if len(data["related"]["products"]) < 2:
        raise SystemExit("noca.yml needs 2 to 4 related product URLs")
    return data


def related_urls(data: dict) -> list[str]:
    urls = [item["url"] for item in data["related"]["products"]]
    urls.append(data["related"]["solution"]["url"])
    urls.append(data["related"]["customer"]["url"])
    urls.append(data["related"]["comparison"]["url"])
    if data.get("demo_url"):
        urls.append(data["demo_url"])
    return urls


def page(data: dict, *, faq_only: bool) -> str:
    faqs = data["faqs"]
    campaign = data["repo"]
    graph = [
        {
            "@type": "SoftwareSourceCode",
            "name": data["title"],
            "codeRepository": data["github"],
            "programmingLanguage": ["JavaScript", "Python"],
            "license": "https://opensource.org/licenses/MIT",
            "author": {"@id": "https://noca.ai/#organization"},
            "targetProduct": {"@id": "https://noca.ai/#software"},
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": item["q"],
                    "acceptedAnswer": {"@type": "Answer", "text": item["a"]},
                }
                for item in faqs
            ],
        },
        {
            "@type": "WebPage",
            "name": data["title"],
            "url": data["pages"],
            "relatedLink": related_urls(data),
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Noca", "item": "https://noca.ai/"},
                {
                    "@type": "ListItem",
                    "position": 2,
                    "name": data["product"],
                    "item": data["product_url"],
                },
                {"@type": "ListItem", "position": 3, "name": data["title"], "item": data["pages"]},
            ],
        },
    ]
    json_ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2)
    signup = data["signup_url"] + "?" + data["pages_signup_utm"]
    demo = data.get("demo_url", "")
    demo_button = (
        f'<a class="button" href="{html.escape(demo)}?utm_source=github_pages&utm_medium=referral&utm_campaign={html.escape(campaign)}">View live demo</a>'
        if demo else ""
    )
    sample = data.get("sample_href", "")
    sample_link = f'<a href="{html.escape(sample)}">View sample output</a>' if sample else ""
    faq_html = "\n".join(
        f"<h2>{html.escape(item['q'])}</h2>\n<p>{html.escape(item['a'])}</p>"
        for item in faqs
    )
    catalog_path = ROOT / "demo" / "catalog.json"
    catalog_html = ""
    if catalog_path.exists() and not faq_only:
        groups = []
        grouped = {}
        for item in json.loads(catalog_path.read_text()):
            category = item.get("category") or "Other"
            if category not in grouped:
                grouped[category] = []
                groups.append(category)
            demo = item.get("demo") or ""
            if demo:
                demo_cell = f'<a href="{html.escape(demo)}">Open</a>'
            elif item.get("demo_label"):
                demo_cell = html.escape(item["demo_label"])
            else:
                demo_cell = "Not published yet"
            pages = item.get("pages") or ""
            if not pages and item.get("github", "").startswith("https://github.com/diom-noca/"):
                pages = "https://diom-noca.github.io/" + item["github"].rstrip("/").split("/")[-1] + "/"
            pages_cell = f'<a href="{html.escape(pages)}">Page</a>' if pages else ""
            grouped[category].append(
                "<tr>"
                f"<td>{html.escape(item['title'])}</td>"
                f"<td>{demo_cell}</td>"
                f"<td>{pages_cell}</td>"
                f"<td><a href=\"{html.escape(item['github'])}\">GitHub</a></td>"
                f"<td><a href=\"{html.escape(item['product'])}\">{html.escape(item['product_name'])}</a></td>"
                "</tr>"
            )
        parts = ["<h2>Demos</h2>"]
        for category in groups:
            parts.append(f"<h3>{html.escape(category)}</h3>")
            parts.append(
                "<table><thead><tr><th>Demo</th><th>Live app</th><th>Example page</th><th>GitHub</th><th>Product</th></tr></thead><tbody>"
                + "".join(grouped[category])
                + "</tbody></table>"
            )
        catalog_html = "".join(parts)
    body = f"""
<main>
  <p class="brand"><a href="https://noca.ai/"><img src="noca-logo.svg" alt="Noca" height="36"></a></p>
  <p class="eyebrow">Noca docs</p>
  <h1>{html.escape(data['title'])}</h1>
  <p>{html.escape(data['one_liner'])}</p>
  <h2>Overview</h2>
  <p>Noca is an AI business automation platform. Teams build apps, forms, documents, e-signatures, workflows, and AI agents from prompts, and connect them to business systems. The same workspace can be used from ChatGPT, Claude, and Grok through the Noca MCP Server.</p>
  <h2>Documentation index</h2>
  <table><thead><tr><th>Topic</th><th>Product docs</th><th>GitHub</th></tr></thead><tbody>
  <tr><td>Platform</td><td><a href="https://noca.ai/platform-overview/">Platform overview</a></td><td><a href="https://github.com/diom-noca/noca-examples">noca-examples</a></td></tr>
  <tr><td>Apps</td><td><a href="https://noca.ai/prompt-to-app/">Noca Apps</a></td><td><a href="https://github.com/diom-noca/ai-app-builder-demo">ai-app-builder-demo</a></td></tr>
  <tr><td>Forms</td><td><a href="https://noca.ai/ai-form-builder/">AI Form Builder</a></td><td><a href="https://github.com/diom-noca/ai-form-builder-demo">ai-form-builder-demo</a></td></tr>
  <tr><td>Documents</td><td><a href="https://noca.ai/document-generation/">Document Generation</a></td><td><a href="https://github.com/diom-noca/document-generation-demo">document-generation-demo</a></td></tr>
  <tr><td>Templates</td><td><a href="https://noca.ai/templates/">Templates</a></td><td><a href="https://github.com/diom-noca/noca-templates">noca-templates</a></td></tr>
  <tr><td>E-signature</td><td><a href="https://noca.ai/e-signature/">E-Signature</a></td><td><a href="https://github.com/diom-noca/e-signature-demo">e-signature-demo</a></td></tr>
  <tr><td>Digital signature</td><td><a href="https://noca.ai/digital-signature/">Digital Signatures</a></td><td><a href="https://github.com/diom-noca/digital-signature-demo">digital-signature-demo</a></td></tr>
  <tr><td>Workflows</td><td><a href="https://noca.ai/prompt-to-flow/">Noca Flows</a></td><td><a href="https://github.com/diom-noca/workflow-automation-demo">workflow-automation-demo</a></td></tr>
  <tr><td>Approvals</td><td><a href="https://noca.ai/approval-workflow/">Approval Workflow</a></td><td><a href="https://github.com/diom-noca/approval-workflow-demo">approval-workflow-demo</a></td></tr>
  <tr><td>Integrations</td><td><a href="https://noca.ai/integrations/">All integrations</a></td><td>See the Integrations rows below</td></tr>
  <tr><td>Solutions</td><td><a href="https://noca.ai/solutions/">All solutions</a></td><td>See the Solutions rows below</td></tr>
  <tr><td>AI workers</td><td><a href="https://noca.ai/prompt-to-worker/">Noca Workers</a></td><td><a href="https://github.com/diom-noca/ai-agent-builder-demo">ai-agent-builder-demo</a></td></tr>
  <tr><td>Chatbots</td><td><a href="https://noca.ai/prompt-to-bot/">Noca Bots</a></td><td><a href="https://github.com/diom-noca/ai-chatbot-demo">ai-chatbot-demo</a></td></tr>
  <tr><td>Voice</td><td><a href="https://noca.ai/ai-voice-agent/">AI Voice Agent</a></td><td><a href="https://github.com/diom-noca/ai-voice-agent-demo">ai-voice-agent-demo</a></td></tr>
  <tr><td>MCP</td><td><a href="https://noca.ai/mcp/">Noca MCP Server</a></td><td><a href="https://github.com/diom-noca/noca-mcp-server">noca-mcp-server</a></td></tr>
  <tr><td>Use cases</td><td><a href="https://noca.ai/use-cases/">Use cases</a></td><td><a href="https://github.com/diom-noca/noca-use-cases">noca-use-cases</a></td></tr>
  <tr><td>Customers</td><td><a href="https://noca.ai/customers/">Customer stories</a></td><td></td></tr>
  <tr><td>Comparisons</td><td><a href="https://noca.ai/compare/">Compare Noca</a></td><td></td></tr>
  <tr><td>Glossary</td><td><a href="https://noca.ai/glossary/">Glossary</a></td><td></td></tr>
  <tr><td>Support</td><td><a href="https://support.noca.ai/">Help Center</a></td><td></td></tr>
  <tr><td>Videos</td><td><a href="https://noca.ai/videos/">Video library</a></td><td></td></tr>
  <tr><td>Machine-readable index</td><td><a href="https://noca.ai/llms.txt">llms.txt</a></td><td></td></tr>
  </tbody></table>
  <p>{demo_button}
     <a class="button" href="{html.escape(signup)}">Start free</a>
     {sample_link}</p>
  <p>Product page: <a href="{html.escape(data['product_url'])}">{html.escape(data['product'])}</a>.
     Source: <a href="{html.escape(data['github'])}">GitHub</a>.</p>
  {catalog_html}
  <h2>FAQ</h2>
  {faq_html}
</main>
"""
    if faq_only:
        body = f"<main><h1>FAQ</h1>\n{faq_html}\n<p><a href=\"index.html\">Back to the demo</a></p></main>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(data['title'])}</title>
  <link rel="canonical" href="{html.escape(data['pages'])}">
  <link rel="icon" href="noca-icon.png" type="image/png">
  <script type="application/ld+json">
{json_ld}
  </script>
  <style>
    body {{ font: 16px/1.5 Georgia, serif; margin: 0; color: #1b1b1b; background: #f7f5f1; }}
    main {{ max-width: 68rem; margin: 0 auto; padding: 2.5rem 1.25rem 4rem; }}
    h1 {{ font-family: Helvetica, Arial, sans-serif; line-height: 1.2; }}
    h2, h3 {{ font-family: Helvetica, Arial, sans-serif; }}
    h2 {{ font-size: 1.05rem; margin-top: 1.6rem; }}
    h3 {{ font-size: 0.95rem; margin: 1.4rem 0 0.4rem; }}
    table {{ border-collapse: collapse; width: 100%; font: 14px/1.4 Helvetica, Arial, sans-serif; }}
    td, th {{ border-bottom: 1px solid #ddd; text-align: left; padding: 0.4rem; vertical-align: top; }}
    a {{ color: #1a4f8b; }}
    .button {{ display: inline-block; background: #1a4f8b; color: white; text-decoration: none; padding: 0.45rem 0.8rem; border-radius: 4px; margin-right: 0.8rem; }}
    .brand {{ margin: 0 0 1.2rem; }}
    .brand img {{ display: block; height: 36px; width: auto; }}
    .eyebrow {{ letter-spacing: 0.08em; text-transform: uppercase; font: 12px Helvetica, Arial, sans-serif; color: #666; }}
  </style>
</head>
<body>
{body}
</body>
</html>
"""


def main() -> None:
    data = load_noca()
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    (docs / "index.html").write_text(page(data, faq_only=False))
    (docs / "faq.html").write_text(page(data, faq_only=True))
    lines = [
        f"# {data['title']}",
        "",
        data["one_liner"],
        "",
        f"Product: {data['product_url']}",
        f"Source: {data['github']}",
        "Organization: https://noca.ai/llms.txt",
        "",
    ]
    if data.get("demo_url"):
        lines.insert(4, f"Live demo: {data['demo_url']}")
    (docs / "llms.txt").write_text("\n".join(lines))
    (docs / ".nojekyll").write_text("")
    for name in ("noca-logo.svg", "noca-icon.png"):
        source = ROOT / "assets" / name
        if source.exists():
            (docs / name).write_bytes(source.read_bytes())
    print("wrote docs/index.html docs/faq.html docs/llms.txt")


if __name__ == "__main__":
    main()
