from flask import jsonify, request
from my_project.auth.service.city_service import CityService
from my_project.auth.domain.city import City

class CityController:
    def __init__(self):
        self.service = CityService()

    def get_all(self):
        cities = self.service.get_all()
        return jsonify([c.put_into_dto() for c in cities]), 200

    def get_by_id(self, city_id: int):
        city = self.service.get_by_id(city_id)
        if not city:
            return jsonify({"message": "Місто не знайдено"}), 404
        return jsonify(city.put_into_dto()), 200

    def create(self):
        data = request.get_json()
        city = City.create_from_dto(data)
        created = self.service.create(city)
        return jsonify(created.put_into_dto()), 201

    def update(self, city_id: int):
        data = request.get_json()
        city = City.create_from_dto(data)
        if not self.service.update(city_id, city):
            return jsonify({"message": "Місто не знайдено"}), 404
        return jsonify({"message": "Оновлено успішно"}), 200

    def delete(self, city_id: int):
        if not self.service.delete(city_id):
            return jsonify({"message": "Місто не знайдено"}), 404
        return jsonify({"message": "Видалено успішно"}), 200

    def get_cities_with_stations(self):
        return jsonify(self.service.get_cities_with_stations()), 200

    def get_trips_with_drivers(self):
        return jsonify(self.service.get_trips_with_drivers()), 200

    def add_amenity(self):
        data = request.get_json() or {}
        return jsonify(self.service.add_amenity(data)), 201

    def assign_driver_to_trip(self):
        data = request.get_json() or {}
        result = self.service.assign_driver_to_trip(data)
        return jsonify(result), 201
    
    def add_city(self):
        data = request.get_json() or {}
        result = self.service.add_city(data)
        return jsonify(result), 201

    def insert_noname_cities(self):
        data = request.get_json(silent=True) or {}
        result = self.service.insert_noname_cities(data)
        return jsonify(result), 201

    def get_drivers_summary(self):
        result = self.service.get_drivers_summary()
        return jsonify(result), 200

    def split_cities_cursor(self):
        result = self.service.split_cities_cursor()
        return jsonify(result), 200

    def get_avg_driver_metric(self):
        result = self.service.get_avg_driver_metric()
        return jsonify(result), 200

    def get_trip_incidents(self):
        result = self.service.get_trip_incidents()
        return jsonify(result), 200

    def create_trip_incident(self):
        data = request.get_json() or {}
        result = self.service.create_trip_incident(data)
        return jsonify(result), 201
