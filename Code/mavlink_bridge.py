import sys
import time
from pymavlink import mavutil
import math


class DroneBridge:
    def __init__(self, connection_string="udpin:0.0.0.0:14550", baud=115200):
        self.connection_string = connection_string
        self.baud = baud
        self.vehicle = None

        self.telemetry = {
            "altitude_m": 0.0,
            "lat": 0.0,
            "lon": 0.0,
            "pitch_deg": 0.0,
            "roll_deg": 0.0,
            "yaw_deg": 0.0,
            "armed": False,
            "mode": "UNKNOWN"
        }

    def connect(self):
        print(
            f"[MAVLink] Opening connection on endpoint: {self.connection_string}...")
        try:
            self.vehicle = mavutil.mavlink_connection(
                self.connection_string, baud=self.baud)
        except Exception as error:
            print(f"[MAVLink ERROR] Socket fail: {error}")
            sys.exit(1)
        print(f"Waiting to 10 seconds...")
        heartbeat = self.vehicle.wait_heartbeat(timeout=10)

        if heartbeat:
            target = self.vehicle.target_system
            component_ID = self.vehicle.target_component
            print(
                f"[MAVLINK SUCCESS] Connected to Autopilot (System ID: {target}, Component ID: {component_ID})")
            return True
        else:
            print(f"[MAVLink WARNING] No flight controller detected.")
            return False

    def request_data(self):
        if not self.vehicle:
            return
        self.vehicle.mav.request_data_stream_send(
            self.vehicle.target_system,
            self.vehicle.target_component,
            mavutil.mavlink.MAV_DATA_STREAM_ALL,
            4,  # TODO: figure out the actual message rate
            1
        )

    def update_telemetry(self):
        if not self.vehicle:
            return False
        has_updated = False

        while True:
            msg = self.vehicle.recv_msg()
            if msg is None:
                break

            msg_type = msg.get_type()
            if msg_type == "GLOBAL_POSITION_INT":
                self.telemetry['lat'] = msg.lat/1e7
                self.telemetry['lon'] = msg.lon/1e7
                self.telemetry['altitude_m'] = msg.relative_alt/1000.0
                has_updated = True

            elif msg_type == "ATTITUDE":
                self.telemetry['roll_deg'] = round(math.degrees(msg.roll), 2)
                self.telemetry['pitch_deg'] = round(math.degrees(msg.pitch), 2)
                self.telemetry['yaw_deg'] = round(math.degrees(msg.yaw), 2)
                has_updated = True

            elif msg_type == "HEARTBEAT":
                self.telemetry['armed'] = bool(
                    msg.base_mode & mavutil.mavlink.MAV_MODE_FLAG_SAFETY_ARMED)
                has_updated = True
        return has_updated

    def trigger_drop(self, servo_channel=9, pwm_open=1900):
        if not self.vehicle:
            print("[ERROR MAVLink] Cannot drop: Vehicle not connected")
            return False

        print(
            f"[ACTION] Triggering drop of payload on Channel {servo_channel} with PWM of {pwm_open}...")
        self.vehicle.mav.command_long_send(
            self.vehicle.target_system,
            self.vehicle.target_component,
            mavutil.mavlink.MAV_CMD_DO_SET_SERVO,
            0,
            servo_channel,
            pwm_open,
            0, 0, 0, 0, 0
        )

        print("[ACTION IS SUCCESSFUL] Release will occur")
        return True


if __name__ == "__main__":
    bridge = DroneBridge(connection_string="udpin:0.0.0.0:14550")
    if bridge.connect():
        bridge.request_data()
        print("\n=== LIVE FLIGHT DATA MONITOR ( Press Ctrl+C to stop this) ===")
        try:
            while True:
                if bridge.update_telemetry():
                    status = bridge.telemetry
                    print(
                        f"Alt: {status['altitude_m']:.2f}m | "
                        f"Coords: ({status['lat']:.5f}, {status['lon']:.5f}) | "
                        f"Roll: {status['roll_deg']}° Pitch: {status['pitch_deg']}° | "
                        f"Armed: {status['armed']}"
                    )
                time.sleep(0.25)
        except KeyboardInterrupt:
            print("\n[MAVLink] Disconnected.")
    else:
        print("[MAVLink] Run was finished with no errors, but no link was present with the FC broadcast. ")
