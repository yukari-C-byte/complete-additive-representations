"""Build the manuscript outside the source tree using pdfLaTeX and BibTeX."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
PAPER = HERE / 'complete-additive-representations.pdf'


def build(work):
    for file in HERE.iterdir():
        if file.suffix in {'.tex', '.sty', '.bib'}:
            shutil.copyfile(file, work / file.name)
    env = dict(os.environ, SOURCE_DATE_EPOCH='1797120000',
               FORCE_SOURCE_DATE='1', TZ='UTC')
    tex = ['pdflatex', '-file-line-error', '-no-shell-escape',
           '-interaction=nonstopmode', '-halt-on-error', 'main.tex']
    for command in (tex, ['bibtex', 'main'], tex, tex, tex):
        proc = subprocess.run(command, cwd=work, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
        if proc.returncode:
            raise SystemExit(proc.stdout.decode('utf-8', 'replace'))
    for file in ('main.log', 'main.blg'):
        lines = (work / file).read_text('utf-8', errors='replace').splitlines()
        print(lines[0])
        for line in lines:
            if re.search('Warning|Overfull|Underfull|Missing character|undefined references'
                         '|multiply defined|Rerun to get|^!', line):
                print(line)
    return (work / 'main.pdf').read_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    op = parser.add_mutually_exclusive_group(required=True)
    op.add_argument('--check', action='store_true', help='require an identical PDF')
    op.add_argument('--output', type=Path, help='save to a new file')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as folder:
        pdf = build(Path(folder))
    print('Built PDF SHA-256', sha256(pdf).hexdigest())
    if args.check:
        if pdf != PAPER.read_bytes():
            raise SystemExit('PDF bytes differ. Check TeX and font versions, then compare with --output.')
        print('PASS identical PDF')
    else:
        with args.output.open('xb') as target:
            target.write(pdf)
        print('Wrote', args.output)


if __name__ == '__main__':
    main()
