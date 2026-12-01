# Publishing the wiki

```bash
git clone https://github.com/anuxlab/EVRP_Benchmark_Datasets.wiki.git
cp -r wiki/* EVRP_Benchmark_Datasets.wiki/
cd EVRP_Benchmark_Datasets.wiki && git add -A && git commit -m "Add EVRP Knowledge Base" && git push
```

Enable the wiki in repository settings first and create any page so the `.wiki` repo exists. `_Sidebar.md` and `_Footer.md` are picked up automatically; push `images/` with the pages. `figs.py` regenerates the figures.
