pet = {
    "type": "object",
    "required": ["name", "type"],
    "properties": {
        "id": {
            "type": "integer"
        },
        "name": {
            # changed from "integer" to "string" - name should be a string, this will fail test
            "type": "string"
        },
        "type": {
            "type": "string",
            "enum": ["cat", "dog", "fish"]
        },
        "status": {
            "type": "string",
            "enum": ["available", "sold", "pending"]
        },
    }
}

order = {
    "type": "object",
    "required": ["pet_id"],
    "properties": {
        "id": {"type": "string"},
        "pet_id": {"type": "integer"}
    }
}