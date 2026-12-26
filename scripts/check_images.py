#!/usr/bin/env python3
"""Check repository Markdown image targets using Python's standard library.

Run: python scripts/check_images.py
For a partial checkout: python scripts/check_images.py --tree-file git-tree.json
The optional tree file is the JSON returned by GitHub's recursive Git tree API.
"""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import argparse
import html
import json
import posixpath
import re


def image_refs(text):
    text = re.sub(r'```[\s\S]*?```', lambda m: '\n' * m[0].count('\n'), text)
    matches = list(re.finditer(r'!\[[^\]\n]*\]\(\s*(<?[^\s)]+>?)', text))
    matches += list(re.finditer(r'<img\b[^>]*?\bsrc=[\"\x27]([^\"\x27]+)', text, re.I))
    for match in sorted(matches, key=lambda m: m.start()):
        yield html.unescape(match[1].strip('<>')), text[:match.start()].count('\n') + 1


def resolve(document, src):
    parsed = urlsplit(src)
    path = unquote(parsed.path)
    if parsed.scheme or parsed.netloc:
        if parsed.netloc in ('github.com', 'raw.githubusercontent.com'):
            prefixes = ('/Linn-Qi/ue-devlog/blob/main/', '/Linn-Qi/ue-devlog/raw/main/',
                        '/Linn-Qi/ue-devlog/raw/refs/heads/main/', '/Linn-Qi/ue-devlog/main/',
                        '/Linn-Qi/ue-devlog/refs/heads/main/')
            for prefix in prefixes:
                if path.startswith(prefix):
                    return path[len(prefix):]
        return None
    if path.startswith('/'):
        prefix = '/Linn-Qi/ue-devlog/raw/main/'
        if path.startswith(prefix):
            return path[len(prefix):]
        return '__INVALID_SITE_ROOT__/' + path.lstrip('/')
    return posixpath.normpath(posixpath.join(posixpath.dirname(document), path))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--tree-file', type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    if args.tree_file:
        tree = json.loads(args.tree_file.read_text())
        files = {x['path'] for x in tree['tree'] if x['type'] == 'blob'}
    else:
        files = {p.relative_to(root).as_posix() for p in root.rglob('*')
                 if p.is_file() and '.git' not in p.relative_to(root).parts}
    errors = []
    refs = 0
    local_refs = 0
    documents = 0
    for path in sorted(files):
        if not path.endswith('.md') or not (root / path).is_file():
            continue
        documents += 1
        for src, line in image_refs((root / path).read_text()):
            refs += 1
            target = resolve(path, src)
            if target is None:
                continue
            local_refs += 1
            if target not in files:
                errors.append(f'{path}:{line}: missing image: {src} -> {target}')
            elif (root / target).is_file():
                with (root / target).open('rb') as f:
                    first = f.read(128)
                if first.startswith(b'version https://git-lfs.github.com/spec/v1'):
                    errors.append(f'{path}:{line}: image resolves to an LFS pointer: {target}')
    print(json.dumps({'documents': documents, 'image_references': refs,
                      'local_image_references': local_refs, 'errors': errors},
                     ensure_ascii=False, indent=2))
    return bool(errors)


if __name__ == '__main__':
    raise SystemExit(main())
