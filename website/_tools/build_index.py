"""Regenerate index.html from days.json. Run from the website folder: python3 _tools/build_index.py"""
import json, html
days = json.load(open("_tools/days.json"))
phases = [
 (1, 7, "Phase 1 · Math foundations", "Vectors, matrices, eigenvectors, calculus, gradient descent"),
 (8, 14, "Phase 2 · Probability & statistics", "Bayes, distributions, MLE/MAP, confidence intervals, A/B tests"),
 (15, 21, "Phase 3 · ML foundations & linear models", "Workflow, regression, regularization, logistic regression, metrics, CV"),
 (22, 28, "Phase 4 · Trees & boosting", "Trees, random forests, XGBoost, LightGBM, CatBoost, imbalance"),
 (29, 35, "Phase 5 · More algorithms, features, explainability", "KNN, Naive Bayes, SVM, clustering, PCA, feature engineering, SHAP"),
 (36, 42, "Phase 6 · Real-world ML, time series, OR / LP", "Leakage, forecasting, linear programming, simplex, PuLP"),
 (43, 49, "Phase 7 · Deep learning", "Neural nets, backprop, PyTorch, optimizers, regularization, CNNs"),
 (50, 56, "Phase 8 · Sequence models & NLP", "RNN/LSTM, preprocessing, TF-IDF, Word2Vec, language models, metrics"),
 (57, 63, "Phase 9 · Transformers & LLMs", "Attention, architectures, tokenization, LLM training, decoding, fine-tuning BERT"),
 (64, 70, "Phase 10 · Fine-tuning, evaluation, retrieval", "LoRA/QLoRA, LLM evaluation, embeddings, vector search"),
 (71, 77, "Phase 11 · RAG, LangChain, agents", "RAG pipeline, LCEL, RAG evaluation, advanced RAG, tool calling"),
 (78, 84, "Phase 12 · LangGraph & production AI", "LangGraph, human-in-the-loop, agent design, MLOps, drift, security"),
 (85, 90, "Phase 13 · Capstone & interview loop", "Capstone build, system design, resume defense, full mocks"),
]
out = []
for a, b, name, sub in phases:
    cards = []
    for n in range(a, b + 1):
        title, kind = days[n - 1]
        cls = {"project": " project", "review": " review"}.get(kind, "")
        cards.append(f'<a class="day{cls}" data-day-card="{n}" href="days/day-{n:02d}.html"><div class="n">Day {n}</div><div class="t">{html.escape(title)}</div></a>')
    out.append(f'<section class="phase"><h3>{name}</h3><div class="sub">Days {a}–{b} · {sub}</div><div class="grid">{"".join(cards)}</div></section>')

page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI/ML 90-Day Plan</title><link rel="stylesheet" href="assets/style.css"></head>
<body>
<header class="topbar"><div class="wrap wide"><a class="brand" href="index.html">AI/ML 90-Day Plan</a>
<nav><a href="pages/projects.html">Projects</a><a href="pages/gap-analysis.html">Resume gaps</a><a href="pages/interview-bank.html">Interview bank</a></nav></div></header>
<main class="wrap wide">
<h1>90 days to AI/ML Scientist interviews</h1>
<p class="lead">2 hours a day. Each day page has the reading material, hands-on practice, interview questions with model answers, and a quiz with answers. Open a day and work top to bottom.</p>
<div class="card"><div data-progress class="progress"><span></span></div><div data-progress-label class="src">0 / 90 days done</div>
<div class="src">Tick "Mark as done" at the top of each day page. Progress is saved in this browser only.</div></div>

<div class="quick">
<a class="card" href="days/day-01.html"><strong>Start: Day 1 →</strong><br><span class="src">Vectors, dot products &amp; similarity</span></a>
<a class="card" href="pages/gap-analysis.html"><strong>Resume gap analysis</strong><br><span class="src">What interviewers will probe, per project</span></a>
<a class="card" href="pages/projects.html"><strong>Projects</strong><br><span class="src">11 small projects + the capstone</span></a>
<a class="card" href="pages/interview-bank.html"><strong>Interview bank</strong><br><span class="src">Python, SQL, case studies, system design, behavioral</span></a>
</div>

<div class="card"><strong>How every day works</strong>
<ol><li><strong>Warm-up (10 min):</strong> answer 3 flashcards from earlier days.</li>
<li><strong>Read</strong> the day's material. Work the examples on paper.</li>
<li><strong>Practice</strong> in your notebook. Solutions are hidden under "Show solution".</li>
<li><strong>Interview questions:</strong> answer out loud first, then open the model answer.</li>
<li><strong>Quiz:</strong> write your answers, then check. Log anything you got wrong.</li></ol>
<div class="legend"><span class="lp">Project day</span><span class="lr">Review / mock day</span><span class="ld">Done</span></div></div>

{"".join(out)}
</main>
<footer class="wrap wide">Built for a 2-hour-a-day schedule. If a day runs over, finish it tomorrow and shift the plan. Don't cram.</footer>
<script src="assets/progress.js"></script>
</body></html>
"""
open("index.html", "w").write(page)
print("index.html written")
