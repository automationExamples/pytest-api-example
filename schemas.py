pet = {
    "type": "object",
    "required": ["name", "type"],
    "properties": {
        "id": {
            "type": "integer"
        },
        #switched name type to string from integer to fix test 1 in test_pet.py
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

#defined new order schemas for use in test_store 
order = {
    "type": "object",
    "required": ["pet_id"],
    "properties": {
        "id": {
            "type": "string"
        },
        "pet_id": {
            "type": "integer"
        }
    }
}


order_update = {
    "type": "object",
    "properties": {
        "status": {
            "type": "string",
            "enum": ["available", "sold", "pending"]
        }
    }
}
