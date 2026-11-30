# Publishing the wiki

1. Enable the wiki in the repository settings and create any first page (so the `.wiki` git repo exists).
2. Clone and copy:

```bash
git clone https://github.com/anuxlab/EVRP_Benchmark_Datasets.wiki.git
cp -r wiki/* EVRP_Benchmark_Datasets.wiki/
cd EVRP_Benchmark_Datasets.wiki
git add -A && git commit -m "Add EVRP Knowledge Base" && git push
```

Notes
- `_Sidebar.md` and `_Footer.md` are picked up automatically by GitHub.
- Figures live in `images/` and are referenced by `https://github.com/anuxlab/EVRP_Benchmark_Datasets/wiki/images/<name>.png` (same convention as the Hadoop wiki), so push the `images/` folder together with the pages.
- `figs.py` regenerates all original figures (matplotlib).
