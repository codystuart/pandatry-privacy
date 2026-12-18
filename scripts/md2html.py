"""Minimal Markdown -> HTML converter for the Pandatry privacy policy page.

Supports the subset used by docs/privacy-policy.md: ATX headings (#-####),
unordered lists (- ), ordered lists (1. ), bold (**), italic (*), links
[text](url), inline code (`), and paragraphs. No external dependencies.

Usage: python3 md2html.py input.md output.html
"""
import html
import re
import sys


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def convert(md: str) -> str:
    out = []
    list_stack = []  # 'ul' or 'ol'

    def close_lists():
        while list_stack:
            out.append(f"</{list_stack.pop()}>")

    for raw in md.splitlines():
        line = raw.rstrip()
        stripped = line.strip()
        if not stripped:
            close_lists()
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            close_lists()
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            continue
        m = re.match(r"^-\s+(.*)$", stripped)
        if m:
            if not list_stack or list_stack[-1] != "ul":
                close_lists()
                out.append("<ul>")
                list_stack.append("ul")
            out.append(f"<li>{inline(m.group(1))}</li>")
            continue
        m = re.match(r"^\d+\.\s+(.*)$", stripped)
        if m:
            if not list_stack or list_stack[-1] != "ol":
                close_lists()
                out.append("<ol>")
                list_stack.append("ol")
            out.append(f"<li>{inline(m.group(1))}</li>")
            continue
        close_lists()
        out.append(f"<p>{inline(stripped)}</p>")
    close_lists()
    return "\n".join(out)


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  body {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
         max-width: 46rem; margin: 2rem auto; padding: 0 1.25rem;
         line-height: 1.6; color: #1b2b1f; background: #f8faf3; }}
  h1 {{ font-size: 1.7rem; border-bottom: 2px solid #3c6842; padding-bottom: .4rem; }}
  h2 {{ font-size: 1.25rem; margin-top: 2rem; color: #2d4e32; }}
  h3 {{ font-size: 1.05rem; margin-top: 1.5rem; }}
  a {{ color: #3c6842; }}
  code {{ background: #e6efe4; padding: .1rem .3rem; border-radius: 4px; }}
  li {{ margin: .3rem 0; }}
  footer {{ margin-top: 3rem; font-size: .85rem; color: #5a6b5d;
            border-top: 1px solid #cfdccb; padding-top: .8rem; }}
</style>
</head>
<body>
{body}
<footer>Source: <a href="https://github.com/codystuart/UltimatePantryTracker">UltimatePantryTracker</a>
(docs/privacy-policy.md). Pandatry is a local-first Android pantry app
(com.pandatry) with no developer-operated server.</footer>
</body>
</html>
"""


def main() -> int:
    src, dst = sys.argv[1], sys.argv[2]
    md = open(src, encoding="utf-8").read()
    title = md.splitlines()[0].lstrip("# ").strip() or "Privacy Policy"
    body = convert(md)
    open(dst, "w", encoding="utf-8").write(TEMPLATE.format(title=title, body=body))
    print(f"wrote {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())