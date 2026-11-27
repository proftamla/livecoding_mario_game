"""Check documentation HTTP routes and Markdown file links, not browser layout."""
import argparse
import json
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import unquote, urlsplit
from urllib.request import urlopen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url',default='http://127.0.0.1:8765')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    errors = []
    count = 0
    for path in [root/'README.md',*sorted((root/'docs').rglob('*.md'))]:
        for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',path.read_text()):
            target = target.strip('<>')
            if target.startswith(('http:','https:','mailto:','#')):
                continue
            file = unquote(urlsplit(target).path)
            if file and not (path.parent/file).resolve().is_file():
                errors.append(f'{path.relative_to(root)}: missing {target}')
            count += 1
    with urlopen(args.url+'/api/documents') as response:
        documents = json.load(response)
    assert any(d['path']=='docs/testing/final-qa.md' for d in documents)
    assert all(d['path']=='README.md' or d['path'].startswith('docs/') for d in documents)
    for route in ['/', '/app.js','/style.css','/vendor/mermaid/dist/mermaid.esm.min.mjs',
                  '/media/milestone-12-meadow.png','/data/milestone-12-native-results.json']:
        with urlopen(args.url+route) as response:
            assert response.status == 200,route
    for route in ['/.git/config','/requirements.txt','/vendor/../../.git/config','/media/../../.git/config','/%2e%2e/.git/config']:
        try:
            urlopen(args.url+route)
            errors.append(f'Unexpectedly served forbidden route: {route}')
        except HTTPError as exc:
            assert exc.code == 404,(route,exc.code)
    report = dict(markdown_links_checked=count,documents=len(documents),errors=errors,
                  scope='HTTP routes and file links only; browser/portrait layout checked separately')
    (root/'docs/testing/final-documentation-results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    assert not errors


if __name__ == '__main__':
    main()
