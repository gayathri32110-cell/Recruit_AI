from hierarchy import hierarchy_matches

missing = [
    "Python",
    "AWS",
    "Java"
]

resume = [
    "FastAPI",
    "EC2",
    "Docker"
]

matched, still_missing = hierarchy_matches(
    missing,
    resume
)

print(matched)

print(still_missing)