# Bio file format

Template for a rebuilt character or monster bio. A section with no lock stays open. Do not invent family, childhood, appearance, home, or relationships to fill a row.

The machine contract is `schemas/bio.schema.json`. A markdown bio carries that identity in front matter: `id`, `type: bio`, `work`, `name`, `kind`, and `status`. The body follows the sections below.

A bio holds the person: identity, history, motive, relationships, capabilities, limits, and what they know. Scene order and reader knowledge belong in the book files. Magic rules that apply to every weaver belong in the magic file. A bio records how this person uses those rules. Writing instructions do not belong in the bio. For Anvernish they live in `domain/anvernish/voice.md`.

Raw talk stays in `domain/anvernish/raw/`. A rebuilt bio is the working file for that person or creature. Clear up sits at the top until the file is reviewed. Contradictions from raw are listed there so they can be decided.

People bios live in `domain/anvernish/world/bios/`. Monster bios live in `domain/anvernish/world/bios/monsters/`. A monster bio uses `kind: monster` and `monster_scope` of `kind` or `individual`.

| Section | Content |
|---|---|
| **Clear up** | Contradictions from raw, and items that still need a decision. |
| **1. Identity** | Name, kind, people, age or era, and role. |
| **2. Place** | Where this person belongs in the world. |
| **3. History** | What has already happened to them. |
| **4. Character** | Motive, temperament, and what they will and will not do. |
| **5. Relationships** | Bonds, enmities, and companions. |
| **6. Capabilities** | What they can do, including weaving if they weave. |
| **7. Limitations** | What they cannot do, costs, and dependencies. |
| **8. Knowledge and belief** | What they know, and what they wrongly believe. |
| **9. Constraints** | Locks that later files must keep. |
| **10. Open** | Unresolved questions about this person. |
