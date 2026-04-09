class Device:
    def turn_on(self):
        pass

    def turn_off(self):
        pass

class TV(Device):
    def turn_on(self):
        print("TV is now ON")

    def turn_off(self):
        print("TV is now OFF")

class Radio(Device):
    def turn_on(self):
        print("Radio is now ON")

    def turn_off(self):
        print("Radio is now OFF")

class RemoteControl:
    def __init__(self, device: Device):
        self.device = device

    def turn_on(self):
        self.device.turn_on()

    def turn_off(self):
        self.device.turn_off()

class AdvancedRemoteControl(RemoteControl):
    def mute(self):
        print("Device is now muted")

tv = TV()
radio = Radio()

remote = RemoteControl(tv)
remote.turn_on()
remote.turn_off()

advanced_remote = AdvancedRemoteControl(radio)
advanced_remote.turn_on()
advanced_remote.mute()
advanced_remote.turn_off()
