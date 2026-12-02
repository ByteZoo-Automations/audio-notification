import { onOff, numeric, enumLookup, identify } from 'zigbee-herdsman-converters/lib/modernExtend';

// Constants
const melodyLookup = {
    doorbell: 1,
    chime: 2,
    bell: 3,
    alert: 4,
    alarm: 5,
    success: 6,
    error: 7,
    symphony_5: 8,
    fur_elise: 9,
    clip: 10,
};

// Default Export
export default {
    zigbeeModel: ['AudioNotification'],
    model: 'AudioNotification',
    vendor: 'ByteZoo.com',
    description: 'Audio Notification Zigbee Device',
    extend: [
        // state: ON plays the melody, OFF stops it; the device reports OFF by itself once the melody has played its repeats
        onOff({ powerOnBehavior: false }),
        // volume in percent, kept by the device across power cycles (Analog Output; the device reports a corrected value
        // itself, so no reporting is configured)
        numeric({
            name: 'volume',
            cluster: 'genAnalogOutput',
            attribute: 'presentValue',
            description: 'Volume in percent: about 82 dB at 1 m at 100 %, 62 dB at 50 %, 0 mutes',
            unit: '%',
            valueMin: 0,
            valueMax: 100,
            valueStep: 1,
            precision: 0,
            access: 'ALL',
            reporting: false,
        }),
        // melody (Multistate Output): the built-in tunes and the sampled clip from the device's flash
        enumLookup({
            name: 'melody',
            lookup: melodyLookup,
            cluster: 'genMultistateOutput',
            attribute: 'presentValue',
            description: 'Melody to play; clip is the WAV file written to the device over USB',
            access: 'ALL',
        }),
        // repeat (Analog Value): 1 plays the melody once, 2 to 10 that many times, 0 until switched off
        numeric({
            name: 'repeat',
            cluster: 'genAnalogValue',
            attribute: 'presentValue',
            description: 'How many times the melody plays: 1 once, 2 to 10 that many times, 0 until switched off',
            valueMin: 0,
            valueMax: 10,
            valueStep: 1,
            precision: 0,
            access: 'ALL',
            reporting: false,
        }),
        identify(),   // Identify button and identify_timeout; the device plays the chime and blinks its LED
    ],
};
