from env.domains.healthcare.healthcare import default_data
from tests import harness as H
from tests.labels import strict_system

DESCRIBED = {"Available", "Unavailable"}


def availabilities(database):
    return {provider["availability"] for provider in database["providers"].values()}


def test_provider_availability_is_spelled_as_its_description_says():
    tasks = H.load_tasks("healthcare")
    assert availabilities(default_data) == DESCRIBED
    assert set().union(*(availabilities(t["initial_database"]) for t in tasks)) == DESCRIBED
    task = next(t for t in tasks if t["id"] == "schedule_appointment#4")
    assert strict_system("healthcare", task).evaluation_get_state_tracker().provider_available("mayo_clinic_rochester")
