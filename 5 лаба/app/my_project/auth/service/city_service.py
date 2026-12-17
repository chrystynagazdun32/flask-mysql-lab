from my_project.auth.dao.city_dao import CityDAO
from my_project.auth.domain.city import City

class CityService:
    def __init__(self):
        self.dao = CityDAO()

    def get_all(self) -> list[City]:
        return self.dao.find_all()

    def get_by_id(self, city_id: int) -> City | None:
        return self.dao.find_by_id(city_id)

    def create(self, city: City) -> City:
        return self.dao.create(city)

    def update(self, city_id: int, city: City) -> bool:
        return self.dao.update(city_id, city)

    def delete(self, city_id: int) -> bool:
        return self.dao.delete(city_id)

    def get_cities_with_stations(self) -> list[dict]:
        return self.dao.get_cities_with_stations()

    def get_trips_with_drivers(self) -> list[dict]:
        return self.dao.get_trips_with_drivers()

    def add_amenity(self, data: dict) -> dict:
        return self.dao.add_amenity(data)

    def assign_driver_to_trip(self, data: dict) -> dict:
        route_code = str(data["route_code"]).strip()
        first_name = str(data["first_name"]).strip()
        last_name = str(data["last_name"]).strip()
        role = str(data.get("role", "MAIN")).strip().upper()
        return self.dao.assign_driver_to_trip(route_code, first_name, last_name, role)
    
    def add_city(self, data: dict) -> dict:
        name = data["name"]
        country = data["country"]
        return self.dao.add_city(name, country)

    def insert_noname_cities(self, data: dict) -> dict:
        start_num = int(data.get("start_num", 1))
        return self.dao.insert_noname_cities(start_num)

    def get_drivers_summary(self) -> list[dict]:
        return self.dao.get_drivers_summary()

    def split_cities_cursor(self) -> list[dict]:
        return self.dao.split_cities_cursor()

    def get_avg_driver_metric(self) -> dict:
        value = self.dao.get_avg_driver_metric()
        return {"avg_driver_metric": value}

    def get_trip_incidents(self) -> list[dict]:
        return self.dao.get_trip_incidents()

    def create_trip_incident(self, data: dict) -> dict:
        return self.dao.create_trip_incident(data)
