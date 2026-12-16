---
title: "AI in 2026 and What to Expect in 2027"
description: "Five stories from the year in AI, from the code behind Signal to the electricity bill, and three predictions for 2027 that we can check next December."
pubDate: 2026-12-16
draft: false
---

<div class="paper-kicker">Technology strategy · December 2026</div>

The number that caught my attention this year was six million. That’s roughly how many lines of code Google DeepMind’s agents wrote to help prove that other code worked as intended.

As a software developer, I’m used to thinking of generated code as something that adds to my review queue. Here was a team generating millions of lines to help with the review itself.

That reversal is why I picked these five stories for my look back at 2026. Each changed my answer to a question I’d ask before spending money on AI. **What can we do now, and how will we know it worked?**

## Coding agents took over the first draft

In February, [OpenAI introduced GPT-5.3-Codex](https://help.openai.com/en/articles/9624314-model-release-notes), a coding agent developers could steer while it worked. By July, [Coinbase reported](https://www.coinbase.com/en-gb/blog/interviewing-engineers-in-the-ai-era-lessons-from-a-year-of-rebuilding) that AI generated nearly all the code it merged. People still reviewed every change.

I wrote about [the numbers behind that shift](/blog/how-fast-is-the-state-of-the-art-moving/) earlier this month. What I’d like to see alongside the percentage of code generated is the time a change spends waiting for review. If a patch takes ten minutes to write and two days to approve, cutting those ten minutes in half buys very little.

## AI helped check the code behind Signal

November brought an intriguing answer to that problem. [Google DeepMind’s AlphaProof Code team](https://deepmind.google/blog/introducing-alphaproof-code/) reported proving specific properties of the code behind the Signal protocol. Human experts reviewed each mathematical statement of what the software should guarantee. Agents then generated more than six million lines in Lean, a language whose proof checker can verify the reasoning.

The distinction matters. A machine can check a proof down to the last step. It takes judgment to notice that the team left an important requirement out of the statement it proved.

## A million letters of DNA at a time

In January, *Nature* published the research behind [AlphaGenome](https://deepmind.google/blog/alphagenome-ai-for-better-understanding-the-genome/), which Google DeepMind first announced in 2025. The model can take in up to a million letters of DNA at once and predict thousands of properties related to how genes are regulated.

What I find interesting here is how the value of a prediction changes with the cost of checking it. A software team can rerun a test in seconds. A lab may have to commit weeks of work to an experiment. Even an imperfect prediction can be valuable if it helps researchers choose which question deserves that time. The experiment still has the last word.

## A quarter of US firms reported using AI

[Anthropic’s December 15 Economic Index](https://www.anthropic.com/research/economic-index-december-2026-report) cites US Census estimates showing that **25% of US firms reported using AI for work**, up from 17% a year earlier. In the information sector, the figure was 46%.

That gap helps explain why the year looked so different depending on whom you asked. A developer surrounded by colleagues using coding agents every day could easily overestimate how far adoption had spread.

The harder question is how much extra work those firms got done. Anthropic found faster productivity growth in industries more exposed to AI. Some of those industries already had a head start long before ChatGPT arrived. Crediting AI with the entire difference would give it a very generous performance review.

## The electricity bill came into focus

In April, the [International Energy Agency](https://www.iea.org/news/data-centre-electricity-use-surged-in-2025-even-with-tightening-bottlenecks-driving-a-scramble-for-solutions) reported that electricity demand from data centers grew **17% in 2025**, compared with 3% for electricity worldwide. Demand at AI-focused facilities grew faster still. Those figures cover the previous calendar year, and the 17% includes data centers running other workloads.

There’s a connection here to those six million lines of Lean. Once generating code gets cheap enough, it becomes reasonable to spend a great deal of computing power checking code too. A falling price per request and a rising electricity bill can make perfect sense together.

## Three predictions for 2027

For all the attention the next generation of models will get, I’m more interested in who will be able to afford what the best models can do today. I have three bets for December 2027.

### 1. Today’s frontier intelligence will cost 90% less

Imagine a company spending $1,000 a month to process a fixed set of customer requests with the cheapest model that meets its quality requirements. If the job requires a frontier model today, **I expect that same job to cost $100 or less a month by the end of 2027**. I’d count every API call, including retries, and keep the quality requirements fixed.

There’s precedent for a drop that steep. [Stanford’s 2025 AI Index](https://hai.stanford.edu/assets/files/hai_ai_index_report_2025.pdf#page=29) found that the price per million tokens for GPT-3.5-level performance on one benchmark fell from $20 in November 2022 to $0.07 in October 2024. That was an older generation of models, and a price per token tells us only part of what a finished job costs.

This is why I keep coming back to [intelligence per dollar](/blog/the-real-llm-race-is-intelligence-per-dollar/). At $1,000 a month, a small business might analyze a sample of its support tickets. At $100, it might read every one.

### 2. A phone or laptop will match today’s cloud models on everyday tasks

[Apple already supports local text generation](https://developer.apple.com/documentation/foundationmodels/detecting-available-apple-foundation-models) on compatible iPhones and Macs. My bet is that by next December, the quality difference will be hard to spot in the work most people do every day.

I’d test a consumer smartphone and a laptop separately, both offline. Give each one an email thread to summarize, a reply to draft, a paragraph to translate and a receipt to extract expenses from. Compare the results with answers saved from a leading cloud model in December 2026, with the model names hidden.

**I’d call the results comparable if each device comes within five percentage points of the cloud model’s acceptance rate on each task.** A fluent summary that drops the deadline fails. So does a perfectly formatted expense report with the wrong total.

### 3. Open-weight models will reach practical parity across most business applications

This is my most ambitious prediction because the competition gets another year to improve too. I’m comparing open-weight models with the best proprietary models **available in December 2027**.

In November, [Artificial Analysis reported](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5/) that the gap between the two groups widened from three points to twelve when it revised its Intelligence Index. A change in what we ask models to do can change how close they look.

Consider a company processing invoices. If two models send the same small share of invoices to a person for review, the deciding question might be whether the company can run one inside its own infrastructure. That choice only makes sense if both models also catch duplicate charges and flag incorrect totals.

I’d test five common applications using real company records with known outcomes. My picks are invoice processing, support ticket routing, internal document search, sales call summaries and contract data extraction. I expect an open-weight model to come within five percentage points of the leading proprietary model’s acceptance rate in at least four of the five, with no increase in serious errors. That’s a practical test of the prediction, though five workflows can only tell us so much about the wider market.

The three bets have a consequence for anyone building software today. I’d save a representative set of requests, the answers people accepted, the mistakes they caught and the cost of getting each job done. A year from now, that record could tell you whether to renegotiate an API contract, run a model yourself or let the customer’s phone do the work.
