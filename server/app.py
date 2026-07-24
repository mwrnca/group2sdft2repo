from flask import Flask, jsonify, make_response, request
from flask_migrate import Migrate #Used to keep track of the version of our db
from models import db, Truck, Driver, Expense, Revenue, Trip
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)


#configure a connection to our local database
app.config['SQLALCHEMY_DATABASE_URI'] =  'sqlite:///tomashi_logistics.db'

# disable modification tracking to use less memory
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# with app.app_context():
#     db.create_all()

migrate = Migrate(app, db)

db.init_app(app)

# new_truck = Truck(plate_numer="KDH308S")
# db.session.add(new_truck)
# db.session.commit()

# new_driver = Driver(name="David")
# db.session.add(new_truck)
# db.session.commit()

#CRUD: Create, Retrieve, Update, Delete
def add_driver():
    data = request.get_json()
    
    new_driver = Driver(name=data["name"])
    db.session.add(new_driver)
    db.session.commit()

    return jsonify(
        {
            "id": new_driver.id,
            "name": new_driver.name
        }
    ), 201
def get_drivers():
    drivers = Driver.query.all()

    # return make_response(drivers, 200)

    print(drivers)

    return jsonify([{"id": driver.id, "name": driver.name} for driver in drivers])

@app.route("/drivers", methods=['GET', 'POST'])
def get_add_drivers():
    if request.method == 'GET':
        return get_drivers()
    return add_driver()



def update_drivers(id):
    data = request.get_json()
    driver = Driver.query.get(id)

    if not driver:
        return jsonify({'error': 'driver not found'}), 404
    if 'name' in data: 
        driver.name = data ['name']

    db.session.commit()
    return jsonify ({'id':driver.id, 'name': driver.name}), 200


def delete_drivers(id): 
    driver = Driver.query.get(id)
    db.session.delete(driver)
    db.session.commit()

    return jsonify({'message': 'driver deleted successfully'}), 200

@app.route("/drivers/<int:id>", methods= ['PATCH','DELETE'])
def update_delete_drivers(id):
    if request.method == 'PATCH':
        return update_drivers()
    return delete_drivers()

@app.route("/trucks", methods=['POST'])
def add_truck():
    data = request.get_json()
    
    new_truck = Truck(plate_number=data["plate_number"])
    db.session.add(new_truck)
    db.session.commit()

    return jsonify(
        {
            "id": new_truck.id,
            "plate_number": new_truck.plate_number 
        }
    ), 201


@app.route("/trips", methods=['POST'])
def add_trip():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request"}), 400

    required_fields = ["trip_date", "origin", "destination", "distance", "truck_id", "driver_id"]
    missing = [field for field in required_fields if field not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    truck = Truck.query.get(data["truck_id"])
    driver = Driver.query.get(data["driver_id"])
    if not truck or not driver:
        return jsonify({"error": "Truck or driver not found"}), 404

    new_trip = Trip(
        trip_date=data["trip_date"],
        origin=data["origin"],
        destination=data["destination"],
        distance=data["distance"],
        truck_id=data["truck_id"],
        driver_id=data["driver_id"]
    )
    db.session.add(new_trip)
    db.session.commit()

    return jsonify({
        "id": new_trip.id,
        "trip_date": new_trip.trip_date,
        "origin": new_trip.origin,
        "destination": new_trip.destination,
        "distance": new_trip.distance,
        "truck_id": new_trip.truck_id,
        "driver_id": new_trip.driver_id
    }), 201
    
@app.route("/trips/<int:id>/driver", methods= ['GET'])
def get_trip_driver(id):
    trip = Trip.query.get(id)
    if not trip:
        return jsonify({"Error":"Trip not found"}, 404)

    driver=trip.driver
    print(driver)


    return jsonify ({"trip":{
        "id": trip.id,
        "trip_date":trip.trip_date,
        "origin":trip.origin,
        "destination":trip.destination,
        "distance":trip.distance,
        "truck_id":trip.truck_id,
        "driver_id":trip.driver_id},
        "driver":{"id":driver.id,
                     "name":driver.name}}), 200





 




if __name__ == '__main__':
    app.run(port=5555, debug=True)


# # configure a connection to our local database
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tomashi-logistics.db'  #URI is Uniform Resource Identifier, which is a string that identifies the location of a resource on the internet. In this case, it is used to specify the location of the database that we want to connect to.
# #URI is Uniform Resource Identifier, which is a string that identifies the location of a resource on the internet. In this case, it is used to specify the location of the database that we want to connect to.

# # disable modification tracking to use less memory and improve performance
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False #This is a configuration option for SQLAlchemy that disables the modification tracking feature. When set to False, it prevents SQLAlchemy from tracking changes to objects and their relationships, which can improve performance and reduce memory usage.

# migrate = Migrate(app, db)

# db.init_app(app) #This line initializes the SQLAlchemy extension with the Flask application instance. It sets up the necessary configurations and prepares the database connection for use within the application.

# if __name__ == '__main__':
#     app.run(port=5555, debug=True) #This line starts the Flask development server and runs the application in debug mode. Debug mode enables features like automatic code reloading and detailed error messages, which are useful during development.