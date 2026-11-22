import json

from extraction.proposition_extraction import extract_propositions

from solver.itinerary_mapper import (
    load_itinerary,
    extract_activities,
    build_activity_lookup,
    verify_all_propositions
)


# ==========================================
# 1. USER REQUIREMENT
# ==========================================

user_requirements = (
    "Plan a 3-day trip to Paris. "
    "I want to visit the Eiffel Tower and Louvre, "
    "with lunch between 13:00 and 14:00."
)


# ==========================================
# 2. EXTRACT PROPOSITIONS
# ==========================================

extraction_result = extract_propositions(user_requirements)

# ExtractionResult is a Pydantic object
propositions = [
    proposition.model_dump()
    for proposition in extraction_result.propositions
]

print("\nExtracted propositions:")
print(json.dumps(propositions, indent=4))


# ==========================================
# 3. LOAD ITINERARY
# ==========================================

itinerary_data = load_itinerary(
    "/home/ishita/MachineReasoning/sample_data/itinerary_Paris,_France.json"
)


# ==========================================
# 4. EXTRACT ACTIVITIES
# ==========================================

activities = extract_activities(itinerary_data)

print("\nTotal activities:", len(activities))


# ==========================================
# 5. BUILD ACTIVITY LOOKUP
# ==========================================

activity_by_id, activity_by_name = build_activity_lookup(
    activities
)


# ==========================================
# 6. RUN UNIFIED VERIFIER
# ==========================================

verification_report = verify_all_propositions(
    propositions,
    activity_by_name
)


# ==========================================
# 7. SAVE REPORT
# ==========================================

with open("verification_report.json", "w") as file:

    json.dump(
        verification_report,
        file,
        indent=4
    )


print("\nVerification Report:")
print(json.dumps(verification_report, indent=4))