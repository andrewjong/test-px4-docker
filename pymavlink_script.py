#!/usr/bin/env python3

import time
from pymavlink import mavutil

def main():
    print("Connecting to PX4 SITL...")
    
    # Connect to PX4 SITL running in the px4-sitl container
    # Using the container name as hostname
    connection_string = "udp:px4-sitl:14540"
    
    try:
        # Create connection
        master = mavutil.mavlink_connection(connection_string)
        
        print(f"Waiting for heartbeat from {connection_string}...")
        
        # Wait for the first heartbeat
        master.wait_heartbeat()
        print(f"Heartbeat received from system {master.target_system}, component {master.target_component}")
        
        # Listen for heartbeats for 30 seconds
        start_time = time.time()
        heartbeat_count = 0
        
        while time.time() - start_time < 30:
            msg = master.recv_match(type='HEARTBEAT', blocking=True, timeout=5)
            if msg:
                heartbeat_count += 1
                print(f"Heartbeat #{heartbeat_count}: System {msg.get_srcSystem()}, "
                      f"Component {msg.get_srcComponent()}, Type {msg.type}, "
                      f"Autopilot {msg.autopilot}, Mode {msg.custom_mode}")
            else:
                print("No heartbeat received in the last 5 seconds")
        
        print(f"\nReceived {heartbeat_count} heartbeats in 30 seconds")
        
    except Exception as e:
        print(f"Error: {e}")
    
    print("Script completed")

if __name__ == "__main__":
    main()
