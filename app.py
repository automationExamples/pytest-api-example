import uuid
from flask import Flask, request
from flask_restx import Api, Resource, fields, Namespace

app = Flask(__name__)
api = Api(app, version='1.0', title='Petstore API',
          description='A simple Petstore API')

# Enums
PET_STATUS = ['available', 'sold', 'pending']
PET_TYPE = ['cat', 'dog', 'fish']

# Models
pet_model = api.model('Pet', {
    'id': fields.Integer(description='The pet ID'),
    'name': fields.String(required=True, description='The pet name'),
    'type': fields.String(required=True, description='The pet type', enum=PET_TYPE),
    'status': fields.String(description='The pet status', enum=PET_STATUS)
})

order_model = api.model('Order', {
    'id': fields.String(readonly=True, description='The order ID'),
    'pet_id': fields.Integer(required=True, description='The ID of the pet')
})

order_update_model = api.model('OrderUpdate', {
    'status': fields.String(description='The pet status', enum=PET_STATUS)
})

# Namespaces
pet_ns = Namespace('pets', description='Pets operations')
store_ns = Namespace('store', description='Store operations')

api.add_namespace(pet_ns)
api.add_namespace(store_ns)

# In-memory data storage
pets = [
    {
        'id': 1, 'name': 'snowball', 'type': 'cat', 'status': 'available'
    },
    {
        'id': 2, 'name': 'ranger', 'type': 'dog', 'status': 'pending'
    },
    {
        'id': 3, 'name': 'flippy', 'type': 'fish', 'status': 'available'
    }
]

orders = {}

'''
Pet Namespace
'''
# Get a list of all pets


@pet_ns.route('/')
class PetList(Resource):
    @pet_ns.doc('list_pets')
    @pet_ns.marshal_list_with(pet_model)
    def get(self):
        """List all pets"""
        return pets

    @pet_ns.doc('create_pet')
    @pet_ns.expect(pet_model)
    @pet_ns.response(409, 'Pet already exists')
    @pet_ns.marshal_with(pet_model, code=201)
    def post(self):
        """Create a new pet"""
        pet = api.payload
        for i in pets:
            if i['id'] == pet['id']:
                api.abort(409, f"Pet with ID {pet['id']} already exists")
        pets.append(pet)
        return pet, 201

@pet_ns.route('/<int:pet_id>')
@pet_ns.response(404, 'Pet not found')
@pet_ns.param('pet_id', 'The pet identifier')
class Pet(Resource):
    @pet_ns.doc('get_pet')
    @pet_ns.marshal_with(pet_model)
    def get(self, pet_id):
        """Fetch a pet by id"""
        pet = next((pet for pet in pets if pet['id'] == pet_id), None)
        if pet is not None:
            return pet
        api.abort(404, f"Pet with ID {pet_id} not found")

@pet_ns.route('/findByStatus')
@pet_ns.param('status', 'The status of the pets to find')
class PetFindByStatus(Resource):
    @pet_ns.doc('find_pets_by_status')
    @pet_ns.marshal_list_with(pet_model)
    def get(self):
        """Find pets by status"""
        status = request.args.get('status')
        if status not in PET_STATUS:
            api.abort(400, 'Invalid pet status {status}')
        if status:
            filtered_pets = [pet for pet in pets if pet['status'] == status]
            return filtered_pets
        
# Store Namespace
@store_ns.route('/order')
class OrderResource(Resource):
    @store_ns.doc('place_order')
    @store_ns.expect(order_model)
    @store_ns.marshal_with(order_model, code=201)
    def post(self):
        """Place a new order"""
        order_data = api.payload
        # Accept either snake_case `pet_id` or camelCase `petId` from clients/tests
        pet_id = order_data.get('pet_id') or order_data.get('petId')
        # If pet_id was provided as string, try to convert to int
        try:
            if pet_id is not None:
                pet_id = int(pet_id)
        except Exception:
            pass
        pet = next((pet for pet in pets if pet['id'] == pet_id), None)

        if pet is None:
            api.abort(404, f"No pet found with ID {pet_id}")
        
        if pet['status'] != 'available':
            api.abort(400, f"Pet with ID {pet_id} is not available for order")

        # Update pet status to pending
        pet['status'] = 'pending'

        # Create and store the order
        order_id = str(uuid.uuid4())
        order_data['id'] = order_id
        orders[order_id] = order_data
        return order_data, 201

@store_ns.route('/order/<string:order_id>')
@store_ns.response(404, 'Order not found')
@store_ns.response(400, 'Invalid status')
@store_ns.param('order_id', 'The order identifier')
class OrderUpdateResource(Resource):
    @store_ns.doc('update_order')
    @store_ns.expect(order_update_model)
    def patch(self, order_id):
        """Update an existing order"""
        if order_id not in orders:
            api.abort(404, "Order not found")

        update_data = request.json
        order = orders[order_id]
        # Determine pet id stored in the order (support multiple key styles)
        pet_id = order.get('pet_id') or order.get('petId') or order.get('petId')
        try:
            if pet_id is not None:
                pet_id = int(pet_id)
        except Exception:
            pass

        pet = next((pet for pet in pets if pet['id'] == pet_id), None)

        if pet is None:
            api.abort(404, f"No pet found with ID {pet_id}")

        # Support different update payload keys used by tests/clients:
        # - 'status' (legacy)
        # - 'orderStatus' and 'petStatus' (test uses these)
        order_status = None
        pet_status = None
        if isinstance(update_data, dict):
            order_status = update_data.get('status') or update_data.get('orderStatus')
            pet_status = update_data.get('petStatus') or update_data.get('status')

        # Update the order status (tests expect arbitrary order status like 'approved')
        if order_status is not None:
            order['status'] = order_status

        # Validate and update the pet status if provided
        if pet_status is not None:
            if pet_status not in PET_STATUS:
                api.abort(400, f"Invalid status '{pet_status}'. Valid statuses are {', '.join(PET_STATUS)}")
            pet['status'] = pet_status

        return {"message": "Order and pet status updated successfully"}

    def get(self, order_id):
        """Retrieve an order by id"""
        if order_id not in orders:
            api.abort(404, "Order not found")
        return orders[order_id]

if __name__ == '__main__':
    app.run(debug=True)
