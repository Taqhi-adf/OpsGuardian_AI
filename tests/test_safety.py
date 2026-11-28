from app.tools.diagnostics import inspect_incident, propose_action

def test_database_signal_is_detected():
    result = inspect_incident("SQL database query timeout")
    assert any("Database signal" in item for item in result)

def test_tools_are_recommendations_not_execution():
    assert "approval" in propose_action("CRITICAL").lower() or "engineer" in propose_action("CRITICAL").lower()
