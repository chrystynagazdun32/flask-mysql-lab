from flask import Blueprint
from my_project.auth.controller.city_controller import CityController

city_bp = Blueprint("cities", __name__)
controller = CityController()

@city_bp.route("/cities", methods=["GET"])
def get_cities():
    return controller.get_all()

@city_bp.route("/cities/<int:city_id>", methods=["GET"])
def get_city(city_id):
    return controller.get_by_id(city_id)

@city_bp.route("/cities", methods=["POST"])
def create_city():
    return controller.create()

@city_bp.route("/cities/<int:city_id>", methods=["PUT"])
def update_city(city_id):
    return controller.update(city_id)

@city_bp.route("/cities/<int:city_id>", methods=["DELETE"])
def delete_city(city_id):
    return controller.delete(city_id)

@city_bp.route("/cities-stations", methods=["GET"])
def get_cities_with_stations():
    return controller.get_cities_with_stations()

@city_bp.route("/trips-drivers", methods=["GET"])
def get_trips_with_drivers():
    return controller.get_trips_with_drivers()

@city_bp.route("/amenities", methods=["POST"])
def add_amenity():
    return controller.add_amenity()

@city_bp.route("/drivers/avg-experience", methods=["GET"])
def get_avg_driver_experience():
    return controller.get_avg_driver_experience()

@city_bp.route("/amenities/split", methods=["POST"])
def split_amenities():
    return controller.split_amenities()

@city_bp.route("/trips-drivers/assign", methods=["POST"])
def assign_driver_to_trip():
    return controller.assign_driver_to_trip()

@city_bp.route("/cities/add", methods=["POST"])
def add_city():
    return controller.add_city()

@city_bp.route("/cities/noname", methods=["POST"])
def insert_noname_cities():
    return controller.insert_noname_cities()

@city_bp.route("/drivers/summary", methods=["GET"])
def get_drivers_summary():
    return controller.get_drivers_summary()

@city_bp.route("/cities/split-cursor", methods=["POST"])
def split_cities_cursor():
    return controller.split_cities_cursor()

@city_bp.route("/drivers/avg-metric", methods=["GET"])
def get_avg_driver_metric():
    return controller.get_avg_driver_metric()

@city_bp.route("/trip-incidents", methods=["GET"])
def get_trip_incidents():
    return controller.get_trip_incidents()

@city_bp.route("/trip-incidents", methods=["POST"])
def create_trip_incident():
    return controller.create_trip_incident()
