import json
from pathlib import Path
from app.agents.incident_graph import classify

cases = json.loads(Path("eval/golden_cases.json").read_text())
correct = 0
for case in cases:
    actual = classify(case)["severity"]
    passed = actual == case["expected_severity"]
    correct += int(passed)
    print(f"{'PASS' if passed else 'FAIL'} | expected={case['expected_severity']} actual={actual} | {case['title']}")
print(f"Rule baseline accuracy: {correct}/{len(cases)} = {correct/len(cases):.1%}")
