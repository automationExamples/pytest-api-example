pet = {
    "type": "object",
    "required": ["name", "type"],
    "properties": {
        "id": {
            "type": "integer"
        },
        "name": {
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


pet_schema = {
    "type": "object",
    "required": ["id", "name", "type", "status"],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "type": {"type": "string"},
        "status": {"type": "string", "enum": ["available", "pending", "sold"]}
    },
    "additionalProperties": False
}

Order = {
    "type": "object",
    "properties": {
        "order_id": {"type": "string"},
        "pet_id": {"type": "integer"},
        "status": {"type": "string"},
        "message": {"type": "string"}
    },
    "required": ["order_id", "pet_id", "status", "message"]
}