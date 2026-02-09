# Bugs Found

## 1. schemas.py - name field has wrong type

The pet schema defines `name` as `"type": "integer"` but pet names are clearly strings (e.g. "snowball", "ranger"). This breaks schema validation for any valid pet response.

Fixed it by changing to `"type": "string"` on line 9.

## 2. app.py line 101 - f-string missing

The error message in the findByStatus endpoint is a plain string instead of an f-string:

```python
api.abort(400, 'Invalid pet status {status}')
```

So when you pass an invalid status, the error message literally shows `{status}` instead of the actual value. Should be `f'Invalid pet status {status}'`.

## 3. app.py PATCH endpoint - order gets updated before validation

In the PATCH handler for `/store/order/{order_id}`, the order status is set on line 154:

```python
order['status'] = update_data['status']
```

But the actual status validation happens later in the if/elif/else block (lines 157-164). If someone sends an invalid status, the order object already has the bad value in memory even though the API returns 400. The validation should happen before mutating the order.
