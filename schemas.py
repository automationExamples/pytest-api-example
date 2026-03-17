pet = {
    "type": "object",
    "required": ["name", "type", "status", "id"],
    "properties": {
        "id": {
            "type": ["integer","string"]
        },
        "name": {
            "type": ["integer","string"]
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
