# updated by AMS on 2024-06-01

pet = {
    "type": "object",
    "required": ["name", "type"],
    "properties": {
        "id": {"type": "integer"},
        "name": {"type": "string"},
        "type": {"type": "string", "enum": ["cat", "dog", "fish"]},
        "status": {"type": "string", "enum": ["available", "pending", "sold"]},
    },
    
    "additionalProperties": False,
}