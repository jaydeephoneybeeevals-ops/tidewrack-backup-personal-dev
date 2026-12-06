# Tidewrack dialogue graph specification

Graphs in `data/dialogue/*.json` are flat JSON objects mapping node IDs to node objects. `DialogueManager.start(path, start_id)` loads the object and enters the named ID (default `start`). The game also uses `logbook`, `radio` and `door` as entry IDs.

A linear node has `speaker` and `text` strings and `next`, either an ID or `null` to finish. A choice node has `speaker`, `text` and a nonempty `choices` array instead of `next`; each choice has `text` and `next` (an ID or `null`). Optional `set_flag` dictionaries on nodes and choices map flag names to values. Node flags are written on entry; choice flags are written when chosen. `GameState` persists flags when a save is written. No `nodes` wrapper, `lines` array, or choice `set` field is used.

```json
{
  "start": {"speaker": "Edith", "text": "The light answered.", "next": "question"},
  "question": {"speaker": "", "text": "Do you believe it?", "choices": [
    {"text": "Yes", "next": "end", "set_flag": {"believer": true, "skeptic": false}}
  ]},
  "end": {"speaker": "", "text": "The lamp turns.", "next": null}
}
```

`DialogueManager.start_ending()` reads `believer`, `skeptic`, `trusted_edith`, and `radioed_tom`. Exactly one belief flag must be true and the trust choice must exist; invalid or incomplete state returns false. The router selects one of eight entries: four belief/trust outcomes, each followed by one of two epilogues selected by Tom contact. The ending scene must call this method; the August lamp-room scaffold does not yet do so.

Run `python3 tests/validate_dialogue.py` before committing. It checks graph shape, references, the presence of a terminal, and reachability from known entry IDs; it reports orphans as warnings and lists flag names written by node or choice. It does not prove every path terminates, validate flag values or exercise the Godot runtime. For new entry IDs, add them to `KNOWN_ENTRIES` in the validator. Run an in-engine playthrough and save/load checks as well.
