# Vehicle Diagnostics Engine

class DiagnosticsEngine:
    def __init__(self, vehicle_data):
        self.vehicle_data = vehicle_data

    def perform_diagnostics(self):
        # Implement diagnostic analysis logic here
        diagnostics_results = self.analyze_data(self.vehicle_data)
        self.alert_if_needed(diagnostics_results)

    def analyze_data(self, data):
        # Example analysis logic; replace with actual logic
        results = {}
        if data['engine_temp'] > 100:
            results['engine_temp'] = 'Warning: Engine temperature is too high!'
        if data['oil_pressure'] < 20:
            results['oil_pressure'] = 'Alert: Oil pressure is low!'
        return results

    def alert_if_needed(self, results):
        for key, message in results.items():
            print(f"{key}: {message}")  # You can change this to a logging mechanism or alert system
