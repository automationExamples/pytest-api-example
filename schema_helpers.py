import jsonschema

#created this file to place helper functions for cleaner code

#helper function to validate pet schemas
def validate_schema(instance, schema):
    try:
        jsonschema.validate(instance=instance, schema=schema)
    except jsonschema.ValidationError as e:
        path = ".".join(str(p) for p in e.path)
        raise AssertionError(
            f"Schema validation error at '{path}': {e.message}"
        ) from e
    
#helper function to safely verify json
def safe_json(response):
    if not response.content:
        return None

    try:
        return response.json()
    except ValueError:
        return None