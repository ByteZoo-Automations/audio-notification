import zigpy.types as t
from zigpy.zcl.clusters.general import AnalogOutput, AnalogValue, MultistateOutput
from zha.application import EntityType
from zhaquirks.builder import QuirkBuilder

# ZHA quirk (v2) for the Audio Notification Zigbee Device

MANUFACTURER = "ByteZoo.com"
MODEL = "AudioNotification"
PLAYER_ENDPOINT = 10
VOLUME_MIN = 0
VOLUME_MAX = 100
REPEAT_MIN = 0
REPEAT_MAX = 10


class Melody(t.enum16):
    """Melody (Multistate Output present value): the built-in tunes and the sampled clip from the device's flash."""

    Doorbell = 1
    Chime = 2
    Bell = 3
    Alert = 4
    Alarm = 5
    Success = 6
    Error = 7
    Symphony_5 = 8
    Fur_Elise = 9
    Clip = 10


# Translation keys of the entities defined by this quirk
ENTITY_TRANSLATION_KEYS: set[str] = set()


def is_default_entity(entity) -> bool:
    """Return whether the entity is one of the generic ZHA entities (not defined by this quirk).

    prevent_default_entity_creation() also removes the entities this quirk adds on the same endpoint and cluster
    unless it is given this filter, which keeps every entity registered through entity_key().
    """
    return getattr(entity, "translation_key", None) not in ENTITY_TRANSLATION_KEYS


def entity_key(translation_key: str) -> str:
    """Register and return the translation key of an entity defined by this quirk."""
    ENTITY_TRANSLATION_KEYS.add(translation_key)
    return translation_key


# The On/Off cluster becomes the usual switch (ON plays the melody, OFF stops it; the device switches itself OFF when
# the melody has played its repeats). The settings below are kept by the device across power cycles.
builder = QuirkBuilder(MANUFACTURER, MODEL).friendly_name(model="Audio Notification", manufacturer=MANUFACTURER)

# Volume in percent (Analog Output): ZHA would create a generic analog-output number for it; this entry replaces that
# with a named one. About 82 dB at 1 m at 100 %, 62 dB at 50 %, 0 mutes.
builder = builder.prevent_default_entity_creation(
    endpoint_id=PLAYER_ENDPOINT, cluster_id=AnalogOutput.cluster_id, function=is_default_entity
).number(
    AnalogOutput.AttributeDefs.present_value.name,
    AnalogOutput.cluster_id,
    endpoint_id=PLAYER_ENDPOINT,
    min_value=VOLUME_MIN,
    max_value=VOLUME_MAX,
    step=1,
    unit="%",
    entity_type=EntityType.CONFIG,
    translation_key=entity_key("volume"),
    fallback_name="Volume",
)

# Melody (Multistate Output): the built-in tunes and Clip, the WAV file written to the device over USB.
builder = builder.prevent_default_entity_creation(
    endpoint_id=PLAYER_ENDPOINT, cluster_id=MultistateOutput.cluster_id, function=is_default_entity
).enum(
    MultistateOutput.AttributeDefs.present_value.name,
    Melody,
    MultistateOutput.cluster_id,
    endpoint_id=PLAYER_ENDPOINT,
    entity_type=EntityType.CONFIG,
    translation_key=entity_key("melody"),
    fallback_name="Melody",
)

# Repeat (Analog Value): 1 plays the melody once, 2 to 10 that many times, 0 until switched off.
builder = builder.prevent_default_entity_creation(
    endpoint_id=PLAYER_ENDPOINT, cluster_id=AnalogValue.cluster_id, function=is_default_entity
).number(
    AnalogValue.AttributeDefs.present_value.name,
    AnalogValue.cluster_id,
    endpoint_id=PLAYER_ENDPOINT,
    min_value=REPEAT_MIN,
    max_value=REPEAT_MAX,
    step=1,
    entity_type=EntityType.CONFIG,
    translation_key=entity_key("repeat"),
    fallback_name="Repeat",
)
builder.add_to_registry()
