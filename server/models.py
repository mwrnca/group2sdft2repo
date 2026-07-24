from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData

metadata = MetaData()

db = SQLAlchemy(metadata=metadata)


class Driver(db.Model):
    
    __tablename__= 'drivers'

    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String)
    trips = db.relationship("Trip", back_populates='driver')


class Truck(db.Model):
    __tablename__='trucks'

    id = db.Column(db.Integer, primary_key = True)
    plate_number = db.Column(db.String)
    expenses = db.relationship('Expense', back_populates='truck')

    # Truck(id=5).expenses -> returns all the expenses of truck with id 5

class Expense(db.Model):
    __tablename__ = 'expenses'

    id = db.Column(db.Integer, primary_key = True)
    amount = db.Column(db.Float)
    description = db.Column(db.String)
    expense_date = db.Column(db.String)
    truck_id = db.Column(db.Integer, db.ForeignKey('trucks.id')) #

    truck = db.relationship('Truck', back_populates='expenses')

    # Expense(id=4).truck -> retruns the details of the truck 


class Trip(db.Model):
    __tablename__= 'trips'

    id = db.Column(db.Integer, primary_key = True)
    trip_date = db.Column(db.String)
    origin = db.Column(db.String)
    distance = db.Column(db.String)
    destination = db.Column(db.String)
    driver_id = db.Column(db.Integer, db.ForeignKey('drivers.id')) 
    truck_id = db.Column(db.Integer, db.ForeignKey('trucks.id')) 

    driver = db.relationship("Driver", back_populates="trips") 
    truck = db.relationship("Truck", backref="trips") 
    # drivers = db.relationship("Driver", back_populates="trips")
    # truck = db.relationship("truck", back_populates="trips")

class Revenue(db.Model):
    __tablename__='revenues'

    id = db.Column(db.Integer, primary_key=True)
    amount = db.Column(db.Float)
    trip_id = db.Column(db.Integer, db.ForeignKey('trips.id')) 

    trips = db.relationship("Trip", backref="trips")

















# from flask_sqlalchemy import SQLAlchemy
# from sqlalchemy import MetaData
# # Metadata is data about database schema, 
# # tables, columns, and constraints. 
# # It provides a way to define and manage the structure of the database in a programmatic way. In this code snippet, we are creating an instance of Metadata and passing it to SQLAlchemy to manage the database schema.
# metadata = MetaData()
# db = SQLAlchemy(metadata=metadata)

# class Drivers(db.Model):
#     __tablename__ = 'drivers'
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String)

# class Truck(db.Model):
#     __tablename__ = 'trucks'
#     id = db.Column(db.Integer, primary_key=True)
#     plate_number = db.Column(db.String)
#     expenses = db.relationship('Expense', backpopulate= 'truck')

#     # Truck(id-5). expenses -> returns all expenses of truck with id 5

# class Trip(db.Model):
#     __tablename__ = 'trips'
#     id = db.Column(db.Integer, primary_key=True)
#     driver_id = db.Column(db.Integer, db.ForeignKey('drivers.id'))
#     truck_id = db.Column(db.Integer, db.ForeignKey('trucks.id'))
#     trip_date = db.Column(db.String)
#     origin = db.Column(db.String)
#     destination = db.Column(db.String)
#     distance_per_km = db.Column(db.Float)

#     drivers = db.relationship("Driver", backref = "drivers") 

# class Expenses(db.Model):
#     __tablename__ = 'expenses'
#     id = db.Column(db.Integer, primary_key=True)
#     amount = db.Column(db.Float)
#     description = db.Column(db.String)
#     truck_id = db.Column(db.Integer, db.ForeignKey('trucks.id'))
#     expenses_date = db.Column(db.String)

#     truck = db.relationship('Truck', backpopulate= 'truck')

# class Revenue(db.Model):
#     __tablename__ = 'revenues'
#     id = db.Column(db.Integer, primary_key=True)
#     amount = db.Column(db.Float)
#     trip_id = db.Column(db.Integer, db.ForeignKey('trips.id'))

#     trips = db.relationship("Trip", backref = "trips")