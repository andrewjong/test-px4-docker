#!/usr/bin/env python3

import time
import socket
from pymavlink import mavutil

def main():
    print("Connecting to PX4 SITL...")
    
    # Wait a bit more for PX4 to fully start
    time.sleep(10)
    
    try:
        # Connect using UDP to the PX4 container
        print("Attempting connection to px4-sitl:14540...")
        master = mavutil.mavlink_connection('udpin:0.0.0.0:14540')
        
        print("Waiting for heartbeat...")
        
        # Wait for the first heartbeat with a long timeout
        master.wait_heartbeat(timeout=60)
        print(f"✓ Heartbeat received from system {master.target_system}, component {master.target_component}")
        
        # Listen for more heartbeats
        heartbeat_count = 1
        start_time = time.time()
        
        while time.time() - start_time < 30:
            msg = master.recv_match(type='HEARTBEAT', blocking=False, timeout=1)
            if msg:
                heartbeat_count += 1
                print(f"Heartbeat #{heartbeat_count}: System {msg.get_srcSystem()}, "
                      f"Component {msg.get_srcComponent()}")
            time.sleep(1)
        
        print(f"\n✓ Successfully received {heartbeat_count} heartbeats!")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    
    print("Script completed")

if __name__ == "__main__":
    main()