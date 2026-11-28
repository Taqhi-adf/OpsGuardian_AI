# Fine-tuning and model adaptation (next milestone)

Do not fine-tune first. Establish a RAG baseline and collect reviewed outcomes.

1. Export only approved, anonymized incident/resolution pairs.
2. Remove credentials, personal data, customer identifiers and secrets.
3. Create instruction records with `instruction`, `input`, `ideal_output`.
4. Split by time or service into train/validation/test to prevent leakage.
5. Measure baseline quality before training.
6. If a model-specific behavior gap remains, evaluate LoRA/QLoRA with a small supported model on a suitable GPU.
7. Compare exact same held-out cases after adaptation.
8. Keep rollback to the previous model and version every dataset/model artifact.

Example record:
```json
{
  "instruction": "Analyze this API incident using the supplied runbook evidence.",
  "input": "API returns HTTP 500 after deployment...",
  "ideal_output": "Summary: ... Likely causes: ... Evidence: ... Next steps: ..."
}
```

This repository does not run GPU fine-tuning. That would be misleading on an 8 GB RAM Windows laptop.
