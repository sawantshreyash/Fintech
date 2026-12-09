# RecoverIQ Risk Scoring

This package is reserved for the risk-scoring workflow.

Suggested stages:
1. Prepare a synthetic, documented dataset.
2. Define and validate permitted input features.
3. Establish an explainable rule-based baseline.
4. Train and evaluate a scikit-learn model against the baseline.
5. Export a versioned model artifact and expose a stable prediction interface to the FastAPI backend.

Do not commit personal/customer financial data or model artifacts containing sensitive data. Risk scores are decision-support signals and should include human review and a documented override process.
