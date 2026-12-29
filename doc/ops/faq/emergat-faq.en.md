---
template: emergat-faq.html
lang: en
description: >-
  Twenty questions for people invited to help build Emergat.
  From studying a river together to signatures, voting and privacy.
---

# Why start our own federation?

**Orbiplex and Emergat · Questions and answers**

Someone invites you to help build Emergat. Perhaps they’d like to entrust
you with one of the founding keys. Or perhaps they’re counting on you to
speak up at just the right moment and say, “Hang on. There’s someone we
haven’t heard from yet.”

To get a sense of what we’d be building together, we’ll meet later on the
banks of an imaginary river that runs through much of the country.

[By the river](#czesc-1) · [Federation](#czesc-2) · [Decisions](#czesc-3) ·
[Privacy](#czesc-4) · [Working together](#czesc-5) ·
[Our first meeting](#spotkanie)

**How far along are we?** *(As of 2026-12-29)*

Emergat is the first public federation we plan to launch using the Orbiplex
infrastructure. It’s also the name of the community building it. Emergat has
already adopted what we call a root charter. We still have to choose the
first Key Guardians and launch the federation.

You can already run a node and try some of the services. We’re still
working on the founding ceremony wizard, collective voting and the
procedures for handling abuse. The story, screens and voting results
are examples.

## I. From conversation to shared knowledge {#czesc-1}

### 1. What exactly is Orbiplex? {#p01}

Orbiplex is [free software](https://en.wikipedia.org/wiki/Free_software)
and a set of rules that let people create spaces of their own online and
connect them to one another. We can talk there, keep a record of what
we’ve agreed on and invite others to work with us.

The Internet has made geographical distance all but irrelevant to the
exchange of information. We’re quite good at getting a message to the other
end of the country. We’re a little less good at figuring out who to send it
to. The social distance can still be considerable.

How do we find people wrestling with a similar problem, compare notes and
get something done together? That’s what the secure, resilient
infrastructure of Orbiplex is for. If we like, we can ask artificial
intelligence to help us find solutions and organize the work. It can also
help us keep our differences of opinion from crowding out what matters in
the conversation.

Imagine a network of bulletin boards, each with its own hosts. If you
remember the old BBSs and Usenet groups, this may sound familiar.

Now, about that river.

A few friends are trying to find out why there are fewer fish in the
river that flows through their towns. Ola has her father’s fishing logs.
Janek keeps water temperature readings from several monitoring stations.
Maja knows people who remember the river before the weir was built.
**How do we piece together what they know when each of them can share
different things on different terms?**

### 2. We already have messaging apps, forums and shared drives. What’s missing? {#p02}

Ask someone who joined today to find the answer to “When did we first
notice the change?” in five years’ worth of conversation. Then ask them
how we know and whether we have permission to quote the person who told
us if we decide to take the matter public.

That one question brings together three
[problems](https://docs.orbiplex.ai/doc/normative/20-vision/VISION/#reverse-adaptation-technology-that-quietly-shapes-relations)
we face on today’s Internet:

- **Who controls the space?** What does a group get to keep when the
  operator of a forum or social network shuts it down or changes the
  terms? We want to run our own nodes and choose whose services we use.

- **Memory.** The version we hear most often can easily eclipse the
  original source. We want to keep an observation together with its date,
  its source and any later correction.

- **The limits of consent.** Ola’s father has agreed to let her compare
  his notes with Janek’s readings. Publishing the entire log is something
  she’ll have to ask him about separately.

### 3. What does it mean to have my own node? {#p03}

You start a program on your computer. Open its dashboard and you’ll see
what you’re working on, your messages and the services you can use. A
service running in the background stores data, checks permissions and
talks to other services like it. That’s your **node**.

When nodes like these work together, we call them a **swarm**.

Several people can use the same node. A library, for instance, might run
one for its readers. Then it’s worth asking who administers the computer,
what they can read and how you’ll get your materials back if the library
stops running the node.

<figure class="emergat-screen">
  <figcaption>Ola’s dashboard · river project <small>Mockup</small></figcaption>
  <dl>
    <dt>Dad’s log, scanned</dt><dd>Only me</dd>
    <dt>Table with names removed</dt><dd>To check</dd>
    <dt>Message to Janek</dt><dd>Draft</dd>
  </dl>
</figure>

### 4. What “organs” does a node have? {#p04}

What do we actually do when we’re trying to find something out? Among
other things, we notice, remember and ask questions. Let’s see how a node
can help us with each of these.

Imagine a morning by the river.

- **Sensorium** helps us notice something.  
  A reader picks up a water temperature reading from the weather station’s
  website and shows where and when it got the reading.

- **Memarium** helps us remember.  
  Ola saves a reading she’s chosen, along with its source and where and when
  the measurement was taken.

- **Inquirium** lets us ask an AI model a question.  
  Ola asks it to look for discrepancies between two large tables.

<figure class="emergat-flow">
  <figcaption>One observation · three things we can do</figcaption>
  <ol>
    <li><b>Sensorium</b> Get a reading</li>
    <li><b>Memarium</b> Save it with its source</li>
    <li><b>Inquirium</b> Ask the model</li>
  </ol>
</figure>

Each arrow shows a possible next step. You can stop at the reading.
You don’t need AI to talk to Janek.

What if we connected Ola’s smartwatch to Sensorium too? With her permission,
it could report that her heart rate went up while she was looking at the
readings. Was she worried? Excited? Had she just run up the stairs? We’ll
have to ask Ola. She’s the one who can tell us what caught her attention and
what might be worth another look. That’s what we mean by [emotions and
meaning as
telemetry](https://docs.orbiplex.ai/doc/normative/30-core-values/CORE-VALUES/#emotions-and-meaning-as-telemetry).

### 5. How can a discovery outlive the conversation? {#p05}

1. Janek has agreed to receive messages from Ola. She picks him from
   her contacts and asks why his graph stops in May. Janek checks his
   notes. That’s when the station moved to the opposite bank.

2. They agree that the whole group ought to know. Janek adds the date
   of the move and a link to the station’s announcement to the thread.

3. **Agora**, a shared bulletin board for exchanging knowledge, accepts
   the signed post. Anyone with access to the thread can read it for as
   long as the service keeps it.

4. A year later, a new researcher sees that the readings before and
   after May came from two different places. She can take that into
   account without ever having read Ola and Janek’s private conversation.

<figure class="emergat-flow">
  <figcaption>A private conversation</figcaption>
  <ol>
    <li><b>Ola’s node</b> Sender</li>
    <li><b>Private message</b> To Janek</li>
    <li><b>Janek’s node</b> Recipient</li>
  </ol>
</figure>

<figure class="emergat-flow">
  <figcaption>A separate decision to share</figcaption>
  <ol>
    <li><b>Janek’s node</b> Author of the post</li>
    <li><b>Agora thread</b> For the group</li>
    <li><b>Researcher’s node</b> Read a year later</li>
  </ol>
</figure>

Janek could have written “The station moved in May” twice, word for
word. The first time he answered Ola. The second time he told the whole
group. **The same words, two different [speech acts](#akty-mowy).**
The rules we agree on for exchanging information, called **protocols**,
let programs preserve that distinction. If Ola wanted to share Janek’s
private reply with everyone, she’d need his separate permission.

In time, other groups join in. Now we need to work out how each group will
recognize the right “bulletin board”.

## II. A federation of our own {#czesc-2}

### 6. What do you mean when you say Emergat will be a federation? {#p06}

**A federation is a circle of nodes that use common rules to check whose
decisions to recognize and on what matters.** If someone claims that their
server provides an official service of the federation, your node checks who
vouched for it and whether they had the authority to do so.

To study the river with others who care about what happens to it, joining an
existing federation might be enough. So why start our own? To decide for
ourselves whom to entrust with each decision and how we can challenge it.
That means maintaining the services and responding when things go wrong, for
instance when someone starts sending spam or deliberately misleading others.

A federation can bring together people with very different interests and
views if they agree on how to communicate, respect one another’s privacy and
make services available to each other. The system supports both economic
exchange and giving services as gifts.

**Orbiplex** is the name of the tools and the rules for working together
that we spell out in contracts.

**Emergat** is the name of the first planned public federation and its
community. You’ll find it under `orbiplex-main` in your node settings.

Anglers, naturalists, rocket module builders, supermarket staff and
programmers can use the same federation. Each community keeps its own way of
governing itself. A joint project can even span federations if both sides
agree on how to work together.

Each community can write its own constitution. It can draw inspiration
from the draft Orbiplex Constitution or explicitly adopt a particular
version, in whole or in part. Running a node or joining a federation
doesn’t imply that consent.

### 7. What exactly are you inviting me to do? {#p07}

For a start, to talk about **what responsibility we’re willing to take
for one another**. We need people around the table who ask different
questions:

- Who’ll make sure we can still find the other nodes after an outage?

- Who’ll take a complaint if it concerns the very person who runs one
  of the servers?

- Who’ll read the rules through the eyes of someone who wasn’t there
  when we wrote them?

You could help write the rules, organize a rehearsal, run a service or
look after a key. We agree on each role separately. Saying yes to a
conversation leaves all those choices open.

### 8. How does a federation come into being? What’s a root pack? {#p08}

First we decide what the federation is for, who gets which powers, when
they lose them and where to take an appeal. In a **root charter** we
write down who can sign changes on behalf of the federation, how to
replace them and what to do if a cryptographic key goes missing. We
choose the Key Guardians, the people authorized to sign the root pack.
We also agree on who’ll start the first services.

<figure class="emergat-flow">
  <figcaption>How our agreements reach the nodes</figcaption>
  <ol>
    <li><b>Agree on rules</b> Root charter</li>
    <li><b>Choose people</b> Key Guardians</li>
    <li><b>Sign the file</b> Root pack</li>
    <li><b>Nodes verify it</b> Work begins</li>
  </ol>
</figure>

The **root pack** is a signed file that tells nodes how to check those
powers. Here’s what a summary might look like on your screen.

<figure class="emergat-screen">
  <figcaption>Root pack · example <small>Mockup</small></figcaption>
  <dl>
    <dt>Federation</dt><dd>Emergat</dd>
    <dt>Release</dt><dd>First</dd>
    <dt>Guardians’ keys</dt><dd>Ola · Maja · Janek</dd>
    <dt>Next ordinary release</dt><dd>2 of 3 keys</dd>
    <dt>First connection</dt><dd>Seed directories</dd>
    <dt>Document to check</dt><dd>Root charter</dd>
  </dl>
</figure>

The file contains the Guardians’ public keys, the rules for checking
signatures, a list of those authorized to endorse services and the first
network addresses a node can try. It also contains **digital fingerprints**
of the charter and, where applicable, the constitution. These are short
strings of characters calculated from the contents of each document. You
can get a copy from anyone. A matching fingerprint lets you check that
you’re reading exactly the version the signers meant you to read.

## III. From the first signature to the limits of power {#czesc-3}

### 9. What am I taking on as a Key Guardian? {#p09}

**Key Guardians**, or Guardians for short, look after and use the keys
that sign the root pack. A federation’s founders can take on this role.
Each of them has to be chosen for it separately. You read the draft and
decide whether you’re willing to sign it. Your signature covers that
exact version. The key itself gives you no right to settle disputes or
read anyone else’s correspondence.

Emergat’s root charter requires at least three keys. With three, an
ordinary change needs signatures from at least two of them. No one
person or organization may control enough keys to reach the threshold
on their own.

In practice, you need time to read proposed changes, a safe place for
a dedicated key and its backup, and a way to alert the others quickly
if you suspect you’ve lost control of the key.

Before accepting the role, agree with the group on **how often you’ll
need to respond, who can help if something goes wrong and how to hand
over to a successor**. In a planned change of Guardians, the outgoing
and incoming groups both approve the transition. Your successor uses
a key of their own.

**Do all the other Guardians need to know my real name?**{#krag-zaufania}

Anyone can verify your signature on the pack using your public key.
They don’t need your real name. The proposed ceremony keeps the details
on your ID card out of the pack. Our [current design for the circle](https://docs.orbiplex.ai/doc/project/40-proposals/107-guardian-powers/#assurance)
does assume, though, that the Guardians know one another.

In a larger federation we’d like to give you a choice. Imagine a circle
of fifteen Guardians. You pick two or three people you trust, tell them
who you are and stay in touch with them directly. The others know you
as “Willow”. When everyone gets a proposed change, you read it and make
up your own mind about signing. Anyone can verify Willow’s signature.
None of your trusted contacts gets your private key or the right to vote
on your behalf.

I can trust you and still have my doubts about the circumstances in
which you might one day have to keep my secret. Do I need to entrust
you with it in the first place?

Someone trying to pressure you into signing a change to the rules might
start by asking the other Guardians who Willow is. Most of them don’t
know. Someone in your small circle of trust could still give away your
name.

This is **an idea we’re considering**. Before we can use it, we need a
way to check that a different person occupies each seat and that nobody
controls enough keys to impose a decision alone. We also need a way to
reach you if one of your contacts is unavailable.

### 10. What will the founding ceremony look like on my computer? {#p10}

Back to our three friends by the river. In this example they all know
one another in person. The planned **Swarm Genesis** wizard guides them
through two rounds. Ola, Maja and Janek sit at a table, each with a
computer. For the next few minutes, take Maja’s seat. Emilia, who’s
coordinating the meeting, collects only the materials meant for exchange.

**Round one · Who’s signing?**

1. Each of you checks the invitation, sets up a separate Guardian profile
   and creates a key on your own computer. You keep the private part
   that lets you sign. Others will use the public part to verify your
   signatures.

2. Emilia receives your signed submissions with the public parts of the
   keys. She checks each key’s fingerprint with its owner over a second
   channel. She puts together a single draft and sends everyone an
   identical file.

**Round two · What are we signing?**

<ol start="3">
  <li>Open the summary. Check the list of Guardians, your key, the documents,
      the thresholds and the scope of the powers you’re granting. Compare
      the draft’s fingerprint over a second channel too, perhaps by phone.</li>
</ol>

<figure class="emergat-screen">
  <figcaption>Review · before signing <small>Mockup</small></figcaption>
  <dl>
    <dt>What we agreed on</dt><dd>Two seed directories</dd>
    <dt>What I see in the draft</dt><dd>Three seed directories</dd>
    <dt>Maja’s decision</dt><dd>I’ll hold off on signing</dd>
  </dl>
</figure>

You ask who runs the third directory. Emilia spots an entry left over
from the rehearsal. She withdraws the draft, removes the entry and sends
out a corrected version. Everyone goes back to the review. Any signatures
on the earlier draft no longer match.

<ol start="4">
  <li>Once everything checks out, you sign on your own computer. The first
      pack needs the signatures of <strong>all the designated Guardians</strong>.
      Our two-out-of-three rule first applies to the next ordinary release.
      If you’ll also be signing endorsements for an organization, the wizard
      will ask you to accept that role separately.</li>
  <li>You exchange signatures and each of you assembles the finished file
      locally. Read the fingerprint of the <strong>entire signed pack</strong>
      aloud and compare it with the others. If even one differs, stop. If
      they all match, install the pack and check the backups on two storage
      media.</li>
</ol>

That’s what a successful ceremony can look like. Someone said “no” and
the group resumed with a corrected version of the agreement.

### 11. How will my node recognize the real Emergat and its services? {#p11}

We call the first pack the root because it’s where your node starts
checking every subsequent change. First you need a fingerprint you can
trust. If the file and the fingerprint came from the same random website,
its owner could have replaced both. It’s worth confirming the fingerprint
independently, perhaps by talking to people who were at the ceremony.

1. Your node compares the fingerprint and verifies the signatures. For
   later releases it also checks whether the previous rules allowed
   each successive change.

2. The pack tells the node where to make its first contacts. A **seed
   directory** helps it find a service.

3. The operator presents a **service passport** describing what the
   service offers. Your node also checks a separate **endorsement** from
   the federation. Unless it can confirm that both documents are still
   valid, it won’t recognize the service as official, even if it found
   it in the directory.

Emergat’s adopted charter entrusts service endorsements to the Guardians
acting together. A single Guardian can withdraw an endorsement. To let
a separate association endorse Agora services, we’d first have to amend
the charter and record that authority in the root pack.

The Guardians can vouch for this being our Agora. As for where the
monitoring station stood in May, I’d ask Janek.

### 12. Who votes, and when does a vote make a difference? {#p12}

It depends on the issue. The federation decides in advance who votes,
how many people have to take part, how many votes in favor are needed
and when the decision is made. Sometimes the community must also agree.

**Electum** is the voting tool we’re designing for these groups to share.
It collects votes, closes the ballot and includes enough information
with the result for others to check the count against the published rules.

Suppose a suspicious update to the node software appears just after the
federation launches. We suspect that someone without authorization has put a
virus-infected copy on the distribution server. In our example, one Guardian
can put the update on hold immediately for a short time. During the initial
period, keeping it on hold requires at least two of the three Guardians to
vote and more than half of those voting to support the motion. An abstention
counts toward participation but adds no support. There are three days to
decide. Without confirmation the temporary hold expires.

<figure class="emergat-screen">
  <figcaption>Vote · keeping the update on hold <small>Mockup</small></figcaption>
  <div class="emergat-scroll" role="region" aria-label="Votes and results" tabindex="0">
    <table class="emergat-tally" aria-label="Examples from the initial period">
      <thead>
        <tr><th>Ola</th><th>Maja</th><th>Janek</th><th>Result</th></tr>
      </thead>
      <tbody>
        <tr><td>Yes</td><td>No vote</td><td>No vote</td><td>No quorum</td></tr>
        <tr><td>Yes</td><td>No</td><td>No vote</td><td>No majority</td></tr>
        <tr><td>Yes</td><td>Yes</td><td>No vote</td><td>Passed</td></tr>
      </tbody>
    </table>
  </div>
</figure>

A quorum tells us whether enough people took part. The approval threshold
tells us whether enough of them backed the motion. This vote concerns
just that one update. Signing a new root pack is a separate act.

Now imagine a federation has authorized an association to endorse services.
Under the proposed rules, fifteen members could vote on whether to back
a new Agora. Once the motion passes, two of three authorized people sign
the endorsement on the association’s behalf. The power to endorse services
alone gives them no say in signing the next root pack.

### 13. Why would the Guardians want a Ulysses pact? {#p13}

In the Greek myth, Odysseus, also known as Ulysses, wanted to hear the
Sirens sing. He asked his crew to tie him to the mast and keep him there
even if he later demanded to be set free.

Which Odysseus should the crew listen to? The one who asked them to tie
him to the mast or the one who’s now telling them to let him go? Suppose
we’re both of them.

Back to that software update. Let’s agree that after 90 days we’ll need
every Guardian’s consent to keep it on hold. We choose the date and the
threshold ourselves. **The pact ties our hands in case we feel like
giving ourselves another 90 days on day 89.**

<figure class="emergat-screen">
  <figcaption>Ulysses pact · enabled <small>Mockup</small></figcaption>
  <p>Keeping an update on hold</p>
  <dl>
    <dt>First 90 days</dt><dd>2 votes in favor suffice</dd>
    <dt>From day 91</dt><dd>All 3 must agree</dd>
    <dt>Extend the initial period</dt><dd>Not allowed</dd>
  </dl>
</figure>

If you choose the pact, you’ll see its terms in a separate section before
you sign the pack. They cover what the Guardians can do between releases.
From then on, the Guardians can only keep or narrow the powers covered
by the pact. The node is meant to reject any attempt to turn the pact off
or expand those powers, even if every Guardian signs it. The pact binds
their successors too. You can shorten the initial period.

From day 91, all it takes is for Janek to be away and Ola and Maja can
no longer keep the update on hold. That’s why we need to see all the
powers covered by the pact together and consider the consequences of
each limit before we sign.

<section class="emergat-vote" aria-label="Comparing voting thresholds"
         data-passed="Passed" data-no-quorum="No quorum"
         data-no-majority="No majority" data-not-unanimous="Not unanimous"
         data-early="Votes cast: {present} of 3. In favor: {yes}."
         data-late="In favor: {yes} of 3.">
  <h4 id="glosowanie">What difference can one vote make?</h4>
  <p>Ola and Maja start by voting to keep the update on hold. Janek
  doesn’t vote. Compare the results for the same votes on two dates.</p>
  <p hidden>Change Janek’s vote from “No vote” to “Yes”, then try other
  combinations. Nothing you do here is sent anywhere.</p>
  <div class="ballots" hidden>
    <label>Ola
      <select aria-label="Vote – Ola">
        <option value="yes" selected>Yes</option>
        <option value="no">No</option>
        <option value="abstain">Abstain</option>
        <option value="absent">No vote</option>
      </select>
    </label>
    <label>Maja
      <select aria-label="Vote – Maja">
        <option value="yes" selected>Yes</option>
        <option value="no">No</option>
        <option value="abstain">Abstain</option>
        <option value="absent">No vote</option>
      </select>
    </label>
    <label>Janek
      <select aria-label="Vote – Janek">
        <option value="yes">Yes</option>
        <option value="no">No</option>
        <option value="abstain">Abstain</option>
        <option value="absent" selected>No vote</option>
      </select>
    </label>
  </div>
  <div class="results" role="status" aria-live="polite" aria-atomic="true">
    <div data-accepted="true">
      Day 30
      <strong>Passed</strong>
      <span>Votes cast: 2 of 3. In favor: 2.</span>
      At least 2 people must vote and more than half of those voting must agree.
    </div>
    <div data-accepted="false">
      Day 91
      <strong>Not unanimous</strong>
      <span>In favor: 2 of 3.</span>
      All three must agree.
    </div>
  </div>
  <button type="button" hidden>Reset example</button>
</section>

## IV. Privacy and accountability {#czesc-4}

### 14. How can I be accountable for what I say under a pseudonym? {#p14}

Your readers may know you only as “Kingfisher”. We call a pseudonym
with a key of its own a **nym**, short for *pseudonym*. Your node
generates it.

Here’s how publishing a signal about the river would work under the
proposed **Nymosium** design.

1. Your federation’s eligibility office knows you as a participant.
   It checks whether you can publish on this particular matter and
   gives you a single-use ticket.

2. Your node presents the ticket to an independent issuer, a Nymosium
   service endorsed by the federation. The ticket contains neither your
   real name nor your permanent participant ID. Nymosium checks the
   ticket and proof that you hold Kingfisher’s key. It issues a
   short-lived certificate allowing you to use that nym for this matter.

3. When you publish, the nodes check the certificate. Readers can see
   the post without learning your name. Five pseudonyms belonging to one
   person shouldn’t count as five independent sources on the same matter
   in the same period.

**Does that make me anonymous?** A pseudonym alone can’t guarantee it. The
eligibility office knows what you’re requesting a ticket for. If you’re the
only person asking about a small tributary and a post appears soon
afterward, the office may put two and two together and guess who wrote it.
The office and the issuer could also identify you by pooling their records.
Before joining, it’s worth finding out who actually controls each of them.

**Can I get tickets ahead of time?**

In the design for the alpha release, you have to specify a particular matter
for each ticket. If you already know you’re interested in readings at the
weir and the state of the tributary, your node could, with your permission,
prepare a certified nym for each in advance. It’s an optional convenience.
The office would know about both matters before you published anything.

We’d also like to find out whether you could get a certificate in advance
without telling either office what you’re interested in. Your node would
bind the nym to the matter you chose only when you published. That’s
**a research question**.

On Agora, you sign opinions and comments as a participant. Before you
publish, check which identity others will see.

### 15. Who will hear a complaint, and how can I appeal? {#p15}

Suppose someone posts the home address of a person who reported a
problem by the river. We need to be able to protect them right away,
perhaps by hiding the post temporarily. A separate review should
establish whether anyone broke the rules and what a proportionate
response would be.

<figure class="emergat-flow">
  <figcaption>What happens to a complaint · in brief</figcaption>
  <ol>
    <li><b>Report</b> Protect the person</li>
    <li><b>Review the post</b> Decision and reasons</li>
    <li><b>Notify</b> Right to appeal</li>
    <li><b>On appeal</b> A fresh review</li>
  </ol>
</figure>

Under the proposed procedure, a panel of people with no conflict of
interest hears the complaint. They assess one specific act. A complaint,
a dispute over whether a post is true or even hundreds of negative
ratings are insufficient grounds for a sanction on their own.

When the ticket is issued, a record of the author’s entitlement is sealed.
Using it requires separate authorization for that one post and the
cooperation of independent people. The service enforcing the decision
checks internally which participant the restriction applies to. The
panel gets neither their name nor a list of their other pseudonyms.

The eligibility office knows that a restriction is in force and what
it covers. It doesn’t receive the text of the post. In a small group
it might still guess which post was involved. The people holding the
sealed record could also work with the operator of the enforcement
service to link a pseudonym to a participant.

In one proposed scenario, a restriction on publishing on a particular
topic lasts 24 hours. There must be at least three separate findings
of misconduct on that topic within 30 days. The order of events matters
too.

Imagine three such posts appeared on Monday. On Tuesday the author’s
device accepted a warning about the first. Even if the panel reviews
the third post on Wednesday, those three posts aren’t enough to trigger
the restriction. Only a further act committed **after the warning** can
meet that condition.

**How do I appeal?** Your private notice will explain the reasons and
how to appeal. The clock starts when you confirm receipt. You can
challenge a single finding or the severity of the restriction. Before
you submit your appeal, you’ll see what the new, independent panel will
see. You decide whether to show them any of your other cases.

Overturning a finding essential to the restriction lifts it. Changing
your pseudonym alone doesn’t.

### 16. What if revealing my identity could put me at risk of retaliation? {#p16}

That’s quite different from taking part in a public discussion.
**A pseudonym won’t be enough.** Even a small detail such as the time
of a shift can give someone away. No technical safeguard can reliably
prevent that.

We’re planning a separate way to ask for help and report abuse in
confidence, including a way to reach someone outside the control of
the operator named in a complaint. With a confidential report, the
recipient may learn who sent it. If you need to report anonymously,
the app must first check whether it can offer that protection.

<figure class="emergat-screen">
  <figcaption>Report · before sending <small>Mockup</small></figcaption>
  <dl>
    <dt>Protection needed</dt><dd>Anonymity</dd>
    <dt>Check result</dt><dd>No verified channel</dd>
    <dt>What was sent?</dt><dd>Nothing. Your draft stayed with you.</dd>
  </dl>
</figure>

We don’t expect to have an anonymous channel in the alpha release. In
that situation the app should refuse to send the report and point you
to independent help outside the app. Even if the person handling reports
later wants to publish a redacted account, they need your separate
permission.

## V. Back to the river {#czesc-5}

### 17. How can a rumor get us investigating something together? {#p17}

“That’s the third time I’ve seen dead fish by the old weir after it
rained. Has anyone upstream noticed anything similar?”

In everyday conversation we might call this gossip. In Orbiplex we
use **rumor** to leave room for uncertainty. **Whisper** lets us draw
attention to something worth looking into before we can explain it.
We think sharing even an incomplete picture can be better than staying
silent, especially when someone is being hurt.

1. Ola separates what she saw from what she suspects. She chooses how
   much to disclose and to whom.

2. Others signal similar observations. Once an agreed threshold is
   reached, they may get an invitation to talk it over. Each person
   decides whether to join.

3. The participants compare dates and photographs. Publishing a joint
   statement on Agora takes a separate decision. You can also choose
   to publish your own rumor right away.

So what have we actually found out? We may know exactly as much about
why the fish died as we did yesterday. But now we know who we can
investigate it with.

### 18. When do I give an opinion and when do I write a comment? {#p18}

Janek shares the first version of a map showing the readings. You can
**rate the map** or **join the conversation about it**.

<figure class="emergat-screen">
  <figcaption>Agora · map of readings · version 1 <small>Mockup</small></figcaption>
  <dl>
    <dt>Opinion</dt><dd>4 out of 5</dd>
    <dt>Comment</dt><dd>Janek, did you allow for the station moving?</dd>
    <dt>Janek’s reply</dt><dd>I’ve got the date now. I’ll add a second point to the map.</dd>
  </dl>
</figure>

An opinion concerns a particular piece of work. You can put it into
words, rate it from 1 to 5 or do both.

A comment adds to a thread where someone can reply to you. Rating the map
leaves Janek’s reputation unchanged.

**What do a rumor, an opinion and a comment have in common?**{#akty-mowy}

When Ola mentions the dead fish, she draws attention to something that moved
her. Her observation could give rise to a **rumor** that becomes a strong
signal when it concerns more people.

When you choose “4 out of 5”, you’re rating the map, a resource someone has
shared. That’s an **opinion**. No central authority manages it.

When you ask Janek about the weather station, you’re asking him to explain
something. That’s a **comment** in a discussion.

If a hundred servers store a copy of your question, how many times did you
actually ask Janek about the station? Once. We call that one act of asking a
**speech act**. Ola’s rumor and your rating of the map are speech acts too.
It’s only when the node software on your computer needs a record of what you
said that it gives the act a tangible form, an artifact with a specific
location, an operator and an owner.

Imagine you’ve posted your opinion on a forum. The owner of the server
hosting the forum wants to bump your rating up to “5 out of 5”. They have
access to the disk. Is that enough to give the map one more star on your
behalf? In Orbiplex, that’s virtually impossible because its architecture
leaves no room for that kind of interference. We call this structural morality.

**The platform owner may keep a record of what you said. Your voice
still belongs to you.** The host may hide a post under the rules
of the service or stop running the server. If you keep the signed
record, it’s still possible to verify what was said.

This principle runs through the entire architecture. On your own node you
choose what you want to say and to whom. You sign that particular statement,
sometimes under a pseudonym. Services carry and store the record. The
recipient’s node can check the signature itself. If the host changed the
four to a five, the signature would no longer match. If you change your mind
once the map is corrected, you’re the one who signs a new rating.

### 19. Can I ask AI for help and keep my materials on my computer? {#p19}

Yes. On Thursday Ola selects an Inquirium mode that keeps all the work
on her computer. She shares just two excerpts from the tables with the AI
assistant and checks the wording of her question. If the local model is
unavailable, the assistant is supposed to stop. Sending materials outside
the node requires separate consent.

<figure class="emergat-screen">
  <figcaption>Assistant · local model <small>Mockup</small></figcaption>
  <dl>
    <dt>Ola</dt><dd>What could throw off a comparison of these readings?</dd>
    <dt>Assistant</dt><dd>The time of day changed in May too. Check the station log.</dd>
  </dl>
</figure>

Why bother with an assistant if Ola has to check the station log anyway?
For one thing, it might occur to her to check the time of day.

The assistant could be wrong. Ola checks the suggestion against the log
and decides what to share with the group. In this mode, the assistant
doesn’t send messages to other people.

**How do I know where the computation took place?**

Choosing a mode says what you consent to. The design also calls for a
report after your query has run. If it’s impossible to confirm where the
work took place, the dashboard should say so plainly.

### 20. How will we meet, and where does Matrix come in? {#p20}

**Friday · In the room.** Janek invites the group into an Orbiplex
workroom to choose where to repeat the measurements along the river.
Ola accepts. Someone else would rather wait and join them in the field.

Matrix is an open standard for messaging. In our example the nodes use
it so people can talk in real time. Each Orbiplex room has its own rules
about who can come in and speak. A Matrix account alone doesn’t give
you that right. A room can also work without Matrix.

<figure class="emergat-screen">
  <figcaption>Room · Saturday’s measurements <small>Mockup</small></figcaption>
  <dl>
    <dt>Ola</dt><dd>I checked the times. Let’s take another reading.</dd>
    <dt>Maja</dt><dd>I can be upstream of the weir at eight.</dd>
    <dt>Janek</dt><dd>I’ll be downstream at the same time.</dd>
  </dl>
</figure>

**Saturday · By the river.** Maja and Janek measure the water temperature
on either side of the weir at the same time. They put the table they
agreed on and a description of their method in the shared archive. They
can do that without archiving the entire conversation.

A year from now, someone we’ve never met will walk down to that same
river. They might start by correcting a mistake we made. It would be
good to make that easy for them.

---

## For our first meeting {#spotkanie}

Bring one problem you haven’t been able to solve on your own. Try
finishing these three sentences.

- Together, I’d like us to…
- I want to take responsibility for…
- Even when I trust someone, I don’t want to give them the right to…

That’s where we can start writing Emergat’s rules.

## For the curious {#dalej}

If you’d like to spend a little longer in a world where the swarm
is already up and running, try the series [I Imagine That…](https://orbiplex.ai/seq/i-imagine-that/).

- [The Swarm Has Opinions](https://orbiplex.ai/seq/i-imagine-that/03-swarm-has-opinions/).
  What’s left of ten years of contributions when you lose your account?
- [The Swarm Gossips](https://orbiplex.ai/seq/i-imagine-that/01-the-swarm-gossips/).
  Four people in different cities feel ill after a meal. How can they
  find out their stories have something in common?
- [The Magazine Publishes Itself](https://orbiplex.ai/seq/i-imagine-that/02-the-magazine-publishes-itself/).
  How can an editorial team working with AI remember how it knows what
  it knows and why it made a particular decision?

Further reading in the Orbiplex documentation.

- [The Orbiplex vision](https://docs.orbiplex.ai/doc/normative/20-vision/VISION/)
- [The root charter and the Guardians’ responsibilities](https://docs.orbiplex.ai/doc/normative/50-constitutional-ops/ORBIPLEX-MAIN-ROOT-CHARTER/)
- [How a node recognizes a federation and its services](https://docs.orbiplex.ai/doc/ops/faq/federation-bootstrap-and-trust-faq/)
- [The Swarm Genesis ceremony](https://docs.orbiplex.ai/doc/project/40-proposals/105-swarm-genesis-founding-ceremony/)
- [Voting with Electum](https://docs.orbiplex.ai/doc/project/40-proposals/103-electum-decision-and-voting-substrate/)
- [Guardians’ powers and the Ulysses pact](https://docs.orbiplex.ai/doc/project/40-proposals/107-guardian-powers/)
- [Nymosium and the limits of confidentiality](https://docs.orbiplex.ai/doc/project/40-proposals/112-nymosium/)
- [Accountability and appeals](https://docs.orbiplex.ai/doc/project/40-proposals/113-federation-accountability-policies-and-delegated-sanction-authority/)
- [Rumors in Whisper](https://docs.orbiplex.ai/doc/project/60-solutions/011-whisper/011-whisper/)
- [Opinions and discussions](https://docs.orbiplex.ai/doc/project/40-proposals/026-resource-opinions-and-discussion-surfaces/)
- [The local assistant](https://docs.orbiplex.ai/doc/project/60-solutions/045-inquirium-assistant-channel/045-inquirium-assistant-channel/)
- [Rooms and the Matrix connection](https://docs.orbiplex.ai/doc/project/60-solutions/036-room/036-room/)
