pet = {
    "type": "object",
    "properties": {
        "id": {"type": ["integer", "string"]},
        "name": {"type": "string"},  # Changed from integer to string
        "status": {"type": "string"},
        "photoUrls": {"type": "array"},
        "tags": {"type": "array"}
    },
    "required": ["name", "status"]
}
