import keypad
import touchio
from adafruit_midi.control_change import ControlChange
from microcontroller import pin

from kmk.extensions.media_keys import MediaKeys
from kmk.keys import KC
from kmk.kmk_keyboard import KMKKeyboard
from kmk.modules.encoder import EncoderHandler
from kmk.modules.midi import MidiKeys
from kmk.modules.potentiometer import PotentiometerHandler
from kmk.scanners import Scanner
from kmk.scanners.keypad import KeysScanner


class TouchScanner(Scanner):
    def __init__(self, pins):
        self.pads = [touchio.TouchIn(p) for p in pins]
        self.pressed = [False] * len(pins)

    @property
    def key_count(self):
        return len(self.pads)

    def scan_for_changes(self):
        for i, pad in enumerate(self.pads):
            touched = pad.value
            if touched != self.pressed[i]:
                self.pressed[i] = touched
                return keypad.Event(i + self.offset, touched)


keyboard = KMKKeyboard()

midi = MidiKeys()
media_keys = MediaKeys()

# 9 touch pads
keyboard.matrix = [
    TouchScanner([
        pin.GPIO5,
        pin.GPIO6,
        pin.GPIO7,
        pin.GPIO8,
        pin.GPIO9,
        pin.GPIO10,
        pin.GPIO11,
        pin.GPIO12,
        pin.GPIO13,
    ]),

    # 4 physical switches
    KeysScanner(
        [
            pin.GPI43, #TX
            pin.GPIO44, # RX
            pin.GPIO1,
            pin.GPIO4,
            
        ],
        value_when_pressed=False,
        pull=True,
    ),
]

# Touch pads play musical notes
# Switches play drum sounds
keyboard.keymap = [[
    KC.MIDI_NOTE(60),
    KC.MIDI_NOTE(62),
    KC.MIDI_NOTE(64),
    KC.MIDI_NOTE(65),
    KC.MIDI_NOTE(67),
    KC.MIDI_NOTE(69),
    KC.MIDI_NOTE(71),
    KC.MIDI_NOTE(72),
    KC.MIDI_NOTE(74),

    KC.MIDI_NOTE(36),
    KC.MIDI_NOTE(38),
    KC.MIDI_NOTE(42),
    KC.MIDI_NOTE(46),
]]

# Rotary encoder
encoder = EncoderHandler()
encoder.pins = (
    (pin.GPIO2, pin.GPIO3, None),
)
encoder.map = [
    ((KC.VOLD, KC.VOLU, KC.NO),)
]

keyboard.modules = [midi, encoder, sliders]


keyboard.extensions = [
    media_keys,
]

if __name__ == '__main__':
    keyboard.go()
