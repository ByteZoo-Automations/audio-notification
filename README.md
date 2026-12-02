# Audio Notification Zigbee Device

The Audio Notification is a small Zigbee speaker for audible notifications. A 40 mm speaker sits in a sealed, 3D-printed sound box with a slotted grille, a tiny amplifier and a Zigbee radio sit underneath, and the device joins your Zigbee network like any other smart switch. Once it is paired, Home Assistant or Zigbee2MQTT can play one of ten melodies at a volume of your choosing, so an automation can ring a doorbell, sound a chime or play an alert tone without a phone, a screen or a cloud service.

![Figure 1 (Audio Notification Zigbee Device)](./Images/Device%20-%204.jpg)

## Description

The device is one box with two chambers:

* Sound box: The upper chamber is a sealed cup behind a five-slot grille, with a 40 x 28.5 mm speaker screwed to the cover over a foam gasket and a felt pad on the floor. The cup is sized to the speaker, so the chime sounds full rather than tinny, and the firmware evens out the resonance of the box.
* Controller: The lower chamber holds a Seeed Studio XIAO ESP32-C6 module and a MAX98357A class-D amplifier module on a small custom circuit board. The XIAO runs the Zigbee radio and the firmware, the amplifier turns the digital audio into 1 W for the speaker, and the whole device is powered through the USB-C port from any 5 V USB adapter. The box comes in a desk version and a wall-mount version.

Everything needed to build the device is in this repository: the [Gerber files](./Gerbers) for the circuit board, the [print files](./Parts) for the box, the [prebuilt firmware](./Binaries), the [Home Assistant and Zigbee2MQTT definitions](./Integrations), and the [assembly diagram, the board polarity guide and the insulation guide](./Guides). The files are firmware version 1.0.0 and revision 1.0 of the circuit board. The design sources of the circuit board and the box and the source code of the firmware are not included.

## Features

In your smart home software the Audio Notification appears as a switch with three settings:

* State: Switching it on plays the melody; switching it off stops it. When the melody has played its repeats, the device switches itself off, so an automation only has to turn it on.
* Volume: From a whisper to a doorbell, in even steps of loudness. At full volume the device reaches about 82 dB at 1 m; half volume is the level of a conversation.
* Melody: `Doorbell`, `Chime`, `Bell`, `Alert`, `Alarm`, `Success` and `Error` are tunes synthesized by the firmware, with the ring of a struck bell or the clean tone of an alarm. `Symphony 5` and `Fur Elise` play the opening motif of Beethoven's Symphony No. 5 and the opening of his Für Elise. `Clip` plays a sound of your own: any WAV file written to the device over USB, up to 25 seconds long, with no need to pair the device again.
* Repeat: Plays the melody once, a number of times, or until it is switched off.

The device remembers its settings, so after a power outage it comes back exactly as it was. An indicator LED blinks until the device has joined a Zigbee network, the `Identify` function of Home Assistant and Zigbee2MQTT plays the chime, and a button inside the box pairs the device with a different network when you move it.

## Benefits

* Notifications you can hear: A phone notification is easy to overlook and a light is easy to miss from another room. A chime from a shelf reaches the whole floor, and the melody tells you what kind of event it is.
* Sounds good: A real speaker in a sealed box, a quality amplifier and a tuned equalizer give a clear, warm chime instead of the rasp of a buzzer. The volume runs from barely audible to loud, so the same device works at a bedside and in a hallway.
* Your own sounds: The clip slot holds a sampled sound of your choice, be it a recorded voice, a bell from a sound library or the chime of your old doorbell.
* Local and private: Zigbee needs no Wi-Fi, no cloud account and no app. The device keeps working when the internet is down, and nothing about your home leaves the house.
* Easy to automate: Because it shows up as an ordinary switch, every automation you already use can drive it. The only additions are a small [converter file](./Integrations/Audio_Notification.mjs) for Zigbee2MQTT or a [quirk file](./Integrations/Audio_Notification.py) for Home Assistant, both in this repository.
* Good for your network: The device is mains powered and acts as a Zigbee router, relaying traffic for battery-powered sensors nearby and extending the reach of your network.
* Affordable and undemanding: It is built from two modules, a handful of common parts, a small circuit board and three 3D-printed parts, and a phone charger is all it needs for power.

## Usage

* Doorbell: Play `Doorbell` or `Fur Elise` when a button by the door is pressed or the gate opens. Several devices on different floors can play the same melody at once, each at its own volume.
* Stale air: Play `Alert` when a carbon dioxide sensor reports stale air, as a reminder to open a window. Set `Repeat` to a few plays, so that the reminder ends by itself.
* Things left open or running: Play `Alert` a few times when the garage door is still open after dark, the freezer door is ajar or the water pump has run longer than it should.
* Household reminders: Let `Chime` announce that the washing machine has finished, that the trash goes out tonight or that it is time for medication, without a notification on everyone's phone.
* Feedback for buttons and routines: `Success` and `Error` give a wall button or a voice command an audible answer: the scene was set, or something did not work.
* Your own voice: Record a short message as the clip and play it when the kids come home or when a package has been delivered.
* Not an alarm: The device is a hobby notifier, not a certified alarm or siren. It can repeat in another room what a certified smoke, gas or carbon monoxide alarm already announces, but never use it in place of one: it stays silent when its power, the Zigbee network or the automation fails.

## Getting Started

Order the circuit board with the [Gerber archive](./Gerbers/Audio_Notification_Gerbers.zip), print the three parts from the [print files](./Parts), solder the few components and the two modules, mount the speaker in the cover and screw the box together. Flash the [prebuilt firmware](./Binaries) to the XIAO ESP32-C6 over USB, plug the device into a USB adapter and allow new devices to join in Zigbee2MQTT or Home Assistant. Once the indicator LED stops blinking, the device is just another switch in your automations: pick the melody, set the volume, switch it on.

The [Audio Notification Zigbee Device User Manual](./Audio%20Notification.md) has the complete bill of materials with part links, step-by-step assembly instructions with photos, the firmware flashing procedure including how to load your own clip, and the setup of the Zigbee2MQTT converter and the Home Assistant quirk.

## Support

There are two support options:

* Free support: Use the [issues](https://github.com/ByteZoo-Automations/audio-notification/issues) of this repository. They are answered on a best-effort basis, with no guaranteed response or resolution time (no SLA).
* Paid support: See [Support Options](https://github.com/ByteZoo-Automations/guides/blob/main/Guides/Support%20Options.md).

## Disclaimer

The Audio Notification is a do-it-yourself design. The assembled device has not been tested or certified against any safety, radio or other regulatory standard. It is not a safety device and not an alarm siren: it sounds only while it has power and the Zigbee network, the coordinator, the smart home software and your automations are running, and its volume can be turned down to zero. It does not replace a certified smoke, gas or carbon monoxide alarm or the siren of a security system; do not rely on it alone to warn people or to protect property. You build and use it at your own risk, and you are responsible for its safety and for its compliance with the laws that apply to you. The content of this repository is provided "as is", without warranty of any kind, under the [MIT License](./LICENSE.md). The prebuilt firmware contains third-party software under its own licenses, listed in [THIRD-PARTY-NOTICES.md](./THIRD-PARTY-NOTICES.md).

<!--- Category: Devices, Tags: Zigbee, Audio Notification --->