# Contributing to Rainline Skills

For a bug report, include the guide ID, language, operating system, Python version, command, expected result and actual result. Remove personal data and credentials. Use a minimal fictional example.

For a new guide, add one unique lowercase ID and four tab-separated prompts in Rainline-Skills/catalog.tsv (EN, RU, PT-BR, ES-AR). Add a matching card in each language guide. For a game workflow add an implementation plan and a repeatable playtest to games/steps.json. Update counts in both READMEs and language pages. Use original material compatible with MIT.

From Rainline-Skills run the following before submitting changes.

```sh
python3 build.py
python3 build.py check
python3 -m unittest -v
node --test games/motion.test.mjs
```

Include the generated files with your changes. Describe which checks ran and which steps still need a device or a third-party service. The check command reports orphaned guides. Review those manually before removing obsolete generated files.
