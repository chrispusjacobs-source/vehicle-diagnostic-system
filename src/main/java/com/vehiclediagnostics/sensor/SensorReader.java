package com.vehiclediagnostics.sensor;

import com.vehiclediagnostics.hardware.OBDAdapter;

/**
 * SensorReader class for reading vehicle sensor data via OBD-II/CAN bus interface
 */
public class SensorReader {
    private OBDAdapter obdAdapter;

    public SensorReader() {
        this.obdAdapter = new OBDAdapter();
    }

    /**
     * Get current engine temperature
     * @return temperature in Celsius, or -1 if unavailable
     */
    public double getEngineTemperature() {
        return obdAdapter.query("010C");
    }

    /**
     * Get oil pressure
     * @return pressure in kPa, or -1 if unavailable
     */
    public double getOilPressure() {
        return obdAdapter.query("014F");
    }

    /**
     * Get battery voltage status
     * @return voltage in volts, or -1 if unavailable
     */
    public double getBatteryVoltage() {
        return obdAdapter.query("STPCV01");
    }

    /**
     * Get fuel level
     * @return fuel level percentage (0-100), or -1 if unavailable
     */
    public double getFuelLevel() {
        return obdAdapter.query("012F");
    }

    /**
     * Get RPM (revolutions per minute)
     * @return RPM value, or -1 if unavailable
     */
    public double getRPM() {
        return obdAdapter.query("010C");
    }

    /**
     * Get vehicle speed
     * @return speed in km/h, or -1 if unavailable
     */
    public double getSpeed() {
        return obdAdapter.query("010D");
    }
}