import snap7

plc = snap7.client.Client()
plc.connect('192.168.1.1', 0, 1)

if plc.get_connected():
    print("Successfully connected to PLC.")
else:
    print("Connection to PLC failed.")
