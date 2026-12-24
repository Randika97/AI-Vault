---
type: tool
name: "AI For Beginners"
category: "Productivity & Knowledge"
category_id: "productivity"
tool_type: "repo"
url: "https://github.com/microsoft/AI-For-Beginners"
repo: "microsoft/AI-For-Beginners"
status: "reviewed"
description: "Microsoft's free 12-week, 24-lesson AI curriculum with PyTorch/TensorFlow notebooks, quizzes and labs."
tags:
  - "tool"
  - "category/productivity"
  - "learning"
  - "course"
  - "deep-learning"
  - "pytorch"
  - "tensorflow"
  - "microsoft"
source_urls: []
source_notes: []
added: "2026-12-24"
---

# AI For Beginners

> [!summary] Microsoft's free 12-week, 24-lesson AI curriculum covering symbolic AI, neural networks, computer vision, NLP and more, with notebooks in PyTorch and TensorFlow, quizzes and labs.

## What it does

- Structured course from the history of AI and symbolic AI (knowledge representation, expert systems) to neural networks built from scratch.
- Computer vision lessons: OpenCV, CNNs, transfer learning, autoencoders/VAEs, GANs, object detection and segmentation.
- NLP lessons: text representation, embeddings, language modeling, RNNs, generative networks and transformers/BERT.
- Also covers genetic algorithms, multi-agent systems and AI ethics. Each lesson has a Jupyter notebook (PyTorch and/or TensorFlow/Keras), and many have labs and quizzes.
- A study guide suggests paths (new to AI, fast track, no GPU), and the course is translated into 50+ languages.

## Best for

- Learning AI and deep-learning fundamentals properly, not just using AI tools.
- Self-paced study or teaching a class with ready-made lessons and labs.
- Understanding what's behind the agents and models collected in this vault.

## Quick start

Clone without the 50+ translations for a much faster download:

```bash
git clone --filter=blob:none --sparse https://github.com/microsoft/AI-For-Beginners.git
cd AI-For-Beginners
git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
```

Then follow [Course Setup](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/0-course-setup/setup.md) and the [study guide](https://github.com/microsoft/AI-For-Beginners/blob/main/study_guide.md). You can also run it in the browser via Binder.

## Things to know

- Runs locally with free tools; no Azure account, subscription or API key is needed. Optional extras show local (Foundry Local) or hosted (Microsoft Foundry, may cost money) models.
- Doesn't cover classic ML (see Microsoft's *ML for Beginners*), business AI, chatbots or deep math.
- Some state-of-the-art material is dated. Older models are shown as history, not as recommendations.
- MIT license (Microsoft).
- Added from a direct GitHub link; no reel source was recorded.

## Repo facts

<!-- repo-facts:start -->
- Repo: [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) · Jupyter Notebook · MIT
- Stars: 72,181 · Forks: 14,157 · Open issues: 11
- Topics: ai, artificial-intelligence, cnn, computer-vision, deep-learning, gan, machine-learning, microsoft-for-beginners, nlp, rnn
- Last push: 2026-12-23
- _Fetched 2026-12-24 from the GitHub API; re-run `fetch` to refresh._
<!-- repo-facts:end -->

## Links

- GitHub: https://github.com/microsoft/AI-For-Beginners
- Course mindmap: http://soshnikov.com/courses/ai-for-beginners/mindmap.html

## Related

- Category: [[Productivity & Knowledge]]
