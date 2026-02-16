import obd

class SensorReader:
    def __init__(self):
        self.connection = obd.OBD()

    def get_speed(self):
        speed_cmd = obd.commands.SPEED
        response = self.connection.query(speed_cmd)
        return response.value.magnitude if response.value else None

    def get_rpm(self):
        rpm_cmd = obd.commands.RPM
        response = self.connection.query(rpm_cmd)
        return response.value.magnitude if response.value else None

    def get_engine_temp(self):
        temp_cmd = obd.commands.EGT
        response = self.connection.query(temp_cmd)
        return response.value.magnitude if response.value else None

    def get_fuel_level(self):
        fuel_cmd = obd.commands.FUEL_LEVEL
        response = self.connection.query(fuel_cmd)
        return response.value.magnitude if response.value else None