# Warmer Communication and Issue-Centered Collaboration

Orbiplex architecture is deliberately cool and procedural. It can be made
warmer and a better catalyst for collaboration that centers on the issue
rather than the person. This need not break its core invariants: identity
separation, the accountability gradient, no central feed, artifact
portability, and the right to exit or fork.

## Warmer Person-to-Person Communication

1. **Local, low-cost spaces with shared memory.** Strengthen Memarium and
   private or semi-private Rooms as places where people can build a shared
   history without stepping straight onto an accountable-nym. Add light,
   local rituals: shared notes, a "group memory" visible only to
   participants, and simple marks such as "I was here with you on this
   issue". Warmth grows from repetition and shared context, not from public
   performance.

2. **Richer context without deanonymization.** Allow selective, temporary
   disclosure of limited context, for example "I have been active in this
   federation for X months", "I have continuity on this issue", or "I
   previously worked on Y". Do this without revealing the participant-id or
   the participant root. It builds local trust without creating a global
   persona.

3. **Small-scale tools before large-scale ones.** Prioritize mechanisms for
   3–15 people (a shared workshop, bounded Rooms with memory, lightweight
   capability sharing) over optimizing straight away for the public Agora.
   This does not rule out using Agora as a service for these small groups.
   Most warmth and real collaboration happen at small scale. The public
   layer can come second.

4. **Weaker, more human signals.** Develop Whisper and similar mechanisms as
   tools for "soft" interest checks ("Who else is thinking about this?",
   "Is it worth raising?") before something becomes a formal proposal or a
   public opinion. This lowers the threshold for joining a conversation.

## Collaboration Catalyzed by Issues, Not Persons

1. **Discovery and attraction through issues and resources, not profiles.**
   The main discovery surface should be organized around problems,
   proposals, resources, and open issues, not around people. Examples: "how
   do we solve X in our federation" or "we need competence Y for Z". A
   person appears as the author of a specific contribution or as someone
   with continuity on a given issue — not as a "character to follow".

2. **Contextual, contribution-bound reputation.** Instead of a global score,
   build a visible, local history of contributions to specific issues:
   signed artifacts, participation in a Room or Corpus, and accepted
   proposals. "This person has continuity on topic X" is a stronger and
   healthier signal than "this person has many followers". Accountable-nym
   continuity supports this naturally, if the UI and discovery surface it.

3. **Shared structures around problems.** Make it easy to create temporary
   or lasting "issue spaces": a shared topic in Agora, a linked Room, a way
   to invite competences through capability passports, and shared memory.
   People are drawn to an open problem and to visible gaps ("We are missing
   someone who can do Y"), not to a charismatic person.

4. **"We need" mechanisms.** Support publishing needs (competences, time,
   perspective) as first-class signed artifacts, on a par with opinions.
   This reverses the dynamic: instead of building a media persona, people
   signal what the issue lacks, and others can join in.

5. **Less visibility for "who speaks", more for "what was said and done".**
   In public issue views, the UI should foreground content, artifact
   history, and aggregate progress by default. Author identity should be
   secondary or require a deliberate click. Accountable-nyms already provide
   accountability. They need not also be tools for building a personal
   brand.

## Guiding Principle

Warmth and collaboration grow best where people can return repeatedly to the
same issue within a bounded group, see shared progress, and bear moderate
costs for their words — without having to become public figures. The
infrastructure already has most of the primitives for this: federations,
Rooms, Memarium, accountable continuity, and portable artifacts. What
remains is for the discovery layer, the UI, and the default paths to center
on issues and small groups rather than on persons and reach.

This does not require breaking existing accountability or privacy
mechanisms. It only requires a deliberate choice about what the system makes
easy and visible.

## Related Documents

- [P013 Whisper](../40-proposals/013-whisper-social-signal-exchange.md)
- [P024 Capability Passports](../40-proposals/024-capability-passports-and-network-ledger-delegation.md)
- [P035 Agora](../40-proposals/035-agora-topic-addressed-record-relay.md)
- [P036 Memarium](../40-proposals/036-memarium.md)
- [P069 Corpus](../40-proposals/069-corpus.md)
- [P070 Room](../40-proposals/070-room-primitive.md)
- [P112 Nymosium](../40-proposals/112-nymosium.md)
