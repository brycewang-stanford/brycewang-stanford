<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" alt="Bryce Wang: agent-native infrastructure for empirical research. A terminal runs a Callaway-Sant'Anna event study with StatsPAI and the chart draws itself." width="100%"></picture>

<p>
  <a href="https://github.com/brycewang-stanford/StatsPAI"><b>StatsPAI</b></a> &nbsp;·&nbsp;
  <a href="https://brycewang-stanford.github.io/StatsPAI/">Docs</a> &nbsp;·&nbsp;
  <a href="https://brycewang-stanford.github.io/statspai-book/">Book</a> &nbsp;·&nbsp;
  <a href="https://brycewang-stanford.github.io/StatsPAI/scorecard/">Evidence scorecard</a> &nbsp;·&nbsp;
  <a href="https://doi.org/10.21105/joss.10604">JOSS paper</a> &nbsp;·&nbsp;
  <a href="mailto:brycew6m@stanford.edu">brycew6m@stanford.edu</a>
</p>

</div>

I build the layer between coding agents and empirical research: estimators with machine-readable schemas, a bridge that lets agents drive Stata, and skill libraries that take an agent from raw data to a reproducible paper. Data Scientist at Stanford REAP and author of [StatsPAI](https://github.com/brycewang-stanford/StatsPAI).

<details>
<summary>The chart in the banner is real output. Reproduce it.</summary>

<br>

It is a Callaway–Sant'Anna event study on the `mpdta` replica bundled with StatsPAI: flat pre-trends, then a negative employment effect once the minimum wage rises.

```python
import statspai as sp

mp = sp.datasets.mpdta()
gt = sp.callaway_santanna(data=mp, y="lemp", t="year", i="countyreal", g="first_treat")
sp.aggte(gt, type="dynamic").plot()
```

</details>

## Flagship

<a href="https://github.com/brycewang-stanford/StatsPAI"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/flagship-dark.svg"><img src="assets/flagship-light.svg" alt="StatsPAI: agent-native Python library for causal inference and applied econometrics" width="100%"></picture></a>

```bash
pip install statspai
```

StatsPAI estimators are checked against R and Stata on the same CSV bytes, module by module. The [evidence scorecard](https://brycewang-stanford.github.io/StatsPAI/scorecard/) reports what matches, what does not, and what has not been checked.

## Tools and evidence

<p align="center">
  <a href="https://github.com/brycewang-stanford/stata-code"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-stata-code-dark.svg"><img src="assets/card-stata-code-light.svg" alt="stata-code: agent-native Stata bridge" width="49%"></picture></a>
  <a href="https://github.com/brycewang-stanford/statspai-book"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-statspai-book-dark.svg"><img src="assets/card-statspai-book-light.svg" alt="statspai-book: Causal Inference with AI Agents, an online book" width="49%"></picture></a>
  <a href="https://github.com/brycewang-stanford/awesome-econometric-books-with-code"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-awesome-econometric-books-with-code-dark.svg"><img src="assets/card-awesome-econometric-books-with-code-light.svg" alt="92 econometrics textbooks with code, 49 of them redone in Python with StatsPAI and checked against Stata" width="49%"></picture></a>
  <a href="https://github.com/brycewang-stanford/p-hacking-skills"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-p-hacking-skills-dark.svg"><img src="assets/card-p-hacking-skills-light.svg" alt="p-hacking-skills: measures specification search by coding agents, with a verifiable ledger" width="49%"></picture></a>
</p>

## Skills and workflows

<p align="center">
  <a href="https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-Auto-Empirical-Research-Skills-dark.svg"><img src="assets/card-Auto-Empirical-Research-Skills-light.svg" alt="Auto-Empirical-Research-Skills: 23,000+ agent skills for empirical research" width="49%"></picture></a>
  <a href="https://github.com/brycewang-stanford/Awesome-Journal-Skills"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-Awesome-Journal-Skills-dark.svg"><img src="assets/card-Awesome-Journal-Skills-light.svg" alt="Awesome-Journal-Skills: journal-specific skill packs" width="49%"></picture></a>
  <a href="https://github.com/brycewang-stanford/Free-Research-Crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-Free-Research-Crew-dark.svg"><img src="assets/card-Free-Research-Crew-light.svg" alt="Free-Research-Crew: a crew of RA agents that works under you as PI" width="49%"></picture></a>
  <a href="https://github.com/brycewang-stanford/Paper-WorkFlow"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-Paper-WorkFlow-dark.svg"><img src="assets/card-Paper-WorkFlow-light.svg" alt="Paper-WorkFlow: staged workflow from research idea to a draft with a replication package" width="49%"></picture></a>
</p>

<br>

<div align="center">

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg"><img src="assets/footer-light.svg" alt="A pixel dinosaur runs and jumps over cacti labelled endogeneity, weak instruments, pre-trends and p-hacking" width="100%"></picture>

</div>
