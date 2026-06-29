from agents.orchestrator import Orchestrator
def test_pipeline():
    r=Orchestrator().execute({"description":"Flood","affected":5})
    assert "alert" in r
