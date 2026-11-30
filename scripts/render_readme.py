"""Render the public directory from the reviewed catalogue using Python 3."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INTRO = """<!-- Generated from catalogue.json by scripts/render_readme.py -->
# :deciduous_tree: awesome-green-extensions

A directory from the Adora Foundation for people who want to understand the environmental impact of browsing. Explore tools that estimate a page’s footprint, reduce browser work or direct revenue to climate projects. Actual energy use depends on the device, network and workload.

Listing is not an endorsement or security audit. Before installing, check the publisher, requested permissions and privacy policy. Each browser link leads to its own store listing. The tables link the listing’s privacy policy when available and fall back to the extension’s general policy.

The tables show badges observed on the date checked. “None observed” says nothing about safety. Permission notes come from static public metadata. An independent audit would need a published report identifying the version and scope examined. The [machine-readable catalogue](catalogue.json) records those evidence types separately.

## Contents
"""


def render(entries):
    categories = list(dict.fromkeys(entry["category"] for entry in entries))
    lines = [INTRO]
    for category in categories:
        lines.append(f"- [{category}](#{category.lower().replace(' ', '-')})")
    lines.append("- [Contribute!](#contribute)")
    for category in categories:
        lines.extend(["", "***", "", f"## {category}"])
        for entry in entries:
            if entry["category"] != category:
                continue
            lines.extend(["", f"### {entry['name']}", "", entry["description"], "",
                          entry["access_summary"] + " " + entry["data_flows"], "",
                          "| Browser listing | Publisher | Last updated | Store badges | Checked | Privacy policy |",
                          "| --- | --- | --- | --- | --- | --- |"])
            for listing in entry["listings"]:
                browser = listing["browser"]
                if listing.get("platform"):
                    browser += f" ({listing['platform']})"
                badges = ", ".join(listing["store_signals"]) or "None observed"
                policy_url = listing.get("privacy_policy") or entry.get("privacy_policy")
                policy = f"[Privacy policy]({policy_url})" if policy_url else "—"
                lines.append(f"| [{browser}]({listing['url']}) | {listing['publisher']} | "
                             f"{listing['last_updated']} | {badges} | {listing['last_checked']} | {policy} |")
            if entry["upstream"]:
                lines.extend(["", f"[Project source]({entry['upstream']})"])
    lines.extend(["", "## Contribute!", "",
                  "Found a green extension or a listing that has changed? "
                  "See the [contributor guide](contributors-guide.md). 💚", ""])
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check the README without writing it")
    args = parser.parse_args()
    output = render(json.loads((ROOT / "catalogue.json").read_text(encoding="utf-8"))["entries"])
    path = ROOT / "README.md"
    if args.check:
        if path.read_text(encoding="utf-8") != output:
            raise SystemExit("README differs from catalogue. Run python3 scripts/render_readme.py")
    else:
        path.write_text(output, encoding="utf-8")
