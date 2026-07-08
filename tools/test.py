from client import MyAir3

myair = MyAir3("192.168.68.85")

if myair.login():
    print("Login OK")

    system = myair.get_system()

    print("System:", system.find(".//name").text)
    print("Current Temp:", system.find(".//centralActualTemp").text)
    print("Target Temp:", system.find(".//centralDesiredTemp").text)

    for i in range(1, 7):

        zone = myair.get_zone(i)

        print(f"\nZone {i}")

        print("Name:", zone.find(".//name").text)
        print("State:", zone.find(".//setting").text)
        print("Damper:", zone.find(".//userPercentSetting").text)

else:
    print("Login failed")
