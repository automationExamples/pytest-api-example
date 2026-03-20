import uuid
from flask import Flask, request
from flask_restx import Api, Resource, fields, Namespace

app = Flask(__name__)
api = Api(app, version='1.0', title='Petstore API',
          description='A simple Petstore API')

# Enums
PET_STATUS = ['available', 'sold', 'pending']
PET_TYPE = ['cat', 'dog', 'fish']
ORDER_STATUS = ['placed', 'approved', 'delivered']  # Added for order statuses

# Models
pet_model = api.model('Pet', {
    'id': fields.Integer(description='The pet ID'),
    'name': fields.String(required=True, description='The pet name'),
    'type': fields.String(required=True, description='The pet type', enum=PET_TYPE),
    'status': fields.String(description='The pet status', enum=PET_STATUS)
})

order_model = api.model('Order', {
    'id': fields.Integer(description='The order ID'),
    'petId': fields.Integer(required=True, description='The ID of the pet'),
    'quantity': fields.Integer(description='The quantity'),
    'shipDate': fields.String(description='The ship date'),
    'status': fields.String(description='The order status', enum=ORDER_STATUS),
    'complete': fields.Boolean(description='Whether the order is complete')
})

order_update_model = api.model('OrderUpdate', {
    'status': fields.String(description='The order status', enum=ORDER_STATUS),
    'petStatus': fields.String(description='The pet status', enum=PET_STATUS)
})

# Namespaces
pet_ns = Namespace('pets', description='Pets operations')
store_ns = Namespace('store', description='Store operations')

api.add_namespace(pet_ns)
api.add_namespace(store_ns)

# In-memory data storage
pets = [
    {
        'id': 0, 'name': 'snowball', 'type': 'cat', 'status': 'available'
    },
    {
        'id': 1, 'name': 'ranger', 'type': 'dog', 'status': 'pending'
    },
    {
        'id': 2, 'name': 'flippy', 'type': 'fish', 'status': 'available'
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
        pet_id = order_data.get('petId')
        pet = next((pet for pet in pets if pet['id'] == pet_id), None)

        if pet is None:
            api.abort(404, f"No pet found with ID {pet_id}")
        
        if pet['status'] != 'available':
            api.abort(400, f"Pet with ID {pet_id} is not available for order")

        # Update pet status to pending
        pet['status'] = 'pending'

        # Use the provided id from the payload (as string for consistency)
        order_id = str(order_data['id'])
        orders[order_id] = order_data
        return order_data, 201

@store_ns.route('/order/<string:order_id>')
@store_ns.response(404, 'Order not found')
@store_ns.response(400, 'Invalid status')
@store_ns.param('order_id', 'The order identifier')
class OrderUpdateResource(Resource):
    @store_ns.doc('get_order')
    @store_ns.marshal_with(order_model)
    def get(self, order_id):
        """Fetch an order by ID"""
        if order_id not in orders:
            api.abort(404, "Order not found")
        return orders[order_id]

    @store_ns.doc('update_order')
    @store_ns.expect(order_update_model)
    def patch(self, order_id):
        """Update an existing order"""
        if order_id not in orders:
            api.abort(404, "Order not found")

        update_data = request.json
        order = orders[order_id]
        pet_id = order['petId']
        pet = next((pet for pet in pets if pet['id'] == pet_id), None)

        if pet is None:
            api.abort(404, f"No pet found with ID {pet_id}")

        # Validate statuses
        if update_data.get('status') and update_data['status'] not in ORDER_STATUS:
            api.abort(400, f"Invalid order status '{update_data['status']}'. Valid statuses are {', '.join(ORDER_STATUS)}")
        if update_data.get('petStatus') and update_data['petStatus'] not in PET_STATUS:
            api.abort(400, f"Invalid pet status '{update_data['petStatus']}'. Valid statuses are {', '.join(PET_STATUS)}")

        # Update the order status
        if 'status' in update_data:
            order['status'] = update_data['status']

        # Update the pet's status
        if 'petStatus' in update_data:
            pet['status'] = update_data['petStatus']

        return {"message": "Order and pet status updated successfully"}

if __name__ == '__main__':
    app.run(debug=True)