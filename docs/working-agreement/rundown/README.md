# Rundown · the working agreement

[Open the interactive board](index.html) · [See the opening nine](opening.png) · [Read the discussion catalog](../../working-agreement.md)

The [brief from James](../../../../.codex/.workspaces/af545cd8--working-guide/03-sources/messages/J16-review-scope.txt) asks for individual pieces, enough evidence to discuss them, a way to rearrange them, a possible narrative and a judgment about what belongs in skills. The proposed arrangements are editable. No layout changes the active guide.

![Nine opening cards grouped around finishing, confidence and agreement](opening.png)

## Start with one card

Open `index.html` in a regular browser with JavaScript enabled. It is self-contained and works offline. A Markdown-only viewer may show the source instead. The [nine-card reading order](orders/table.md) works without JavaScript.

1. Select **AT11**. James described refining work past the original finish line as a daily problem. Compare its benefit and tradeoff. Open **Connections** to see the role of an observable finish.
2. Try **EV07** and **EV25** together. Search by ID with `/`. Add EV25 to the opening rundown and compare what an estimate communicates with what happens when every estimate falls between 96% and 99%. On either card select **Try the source example**. Compare four sources, then change one observation in the same 20 runs. [Read the exercise](critical-reading.md) for the two claims that respond differently.
3. Select **EV14**. Follow the input to its immediate and later consequences. [The earlier length correction](../lineage.md) shows why one claim could survive while a dependent conclusion needs another look.

## Five arrangements of the same files

| View | Open without the board | How to use it |
|---|---|---|
| Rundown | [First conversation](orders/table.md) | Nine starting cards. Add or take out individual cards to make a smaller agenda. Every card stays in the library. |
| Narrative | [A possible reading order](orders/story.md) | Fourteen sections move from purpose to goals, evidence, agency, attention, continuity and finishing. Diagnostics and procedures follow. Change the section order to test a different account. |
| Needs | [What James needs to do](orders/needs.md) | Follow a concern across sections, such as protecting attention or recovering the original purpose. |
| Placement | [Possible homes](orders/homes.md) | Try a card in the operating contract, global guide, a skill, settings, Veracity, a display or the open group. A setting here is a possibility to investigate. |
| Skills | [Review bundles](orders/skills.md) · [Assessment](skills.md) | Compare fourteen groupings of relevant cards. Supporting principles are included for discussion. They need not all become procedures. |

Narrative, Needs and Placement each contain every card exactly once. The other two views are selections. Moving a card changes only the current order. Its review note and flag follow the ID through every view.

## Rearrange and share a draft

- Drag a card, or use **Move card** to choose a section and position. The menu at the top of each section edits its name, purpose and position. **Sections** shows the purpose of each section and lets you move whole sections with the arrows. **Read in order** previews the sequence.
- Use **Notes** to retain a reason, objection, source or question. **Discuss**, **Question** and **Revisit** are review flags. Selecting a flag cannot approve a proposal. Undo and redo work during the current session.
- With browser storage available, edits persist for this file in the same browser. The status line reports a storage limitation or a conflicting tab. Local storage is private to that browser. A new browser, a copied file or clearing storage can lose access to that draft.
- **Save & load → Export snapshot** preserves all five arrangements, notes and flags as JSON. **Export reading order** produces a human-readable Markdown copy of the current view. The JSON can be reopened using **Save & load**. A changed source revision, duplicate card or malformed section is rejected before replacement. Keep the earlier export for reconciliation.
- For us to work on the same draft, give the card IDs in conversation or bring the exported JSON back to this workspace. A browser-only note is invisible to the assistant. The board has no network service or live synchronization.

## What lives where

- [Card index](card-index.md) links to every independent file in [cards](cards/). The stable ID identifies the idea. The title, benefit, tradeoff, excerpt, question and proposed dependencies live in that file. The speaker label identifies the source, not the author of the entire card.
- [Source map](source-map.md) cross-references the 45 v2 labels, sixteen historical Veracity stubs, earlier guide material, James’s messages and the assistant’s proposals. The excerpts give a reason to discuss an idea. They do not demonstrate that it works.
- [Orders](orders/) compose cards into sections. Within each file, the headings define the sections, the short paragraphs describe their roles, and the linked lists establish order. The [narrative](orders/story.md) is one candidate, with operational detail deliberately grouped toward the end.
- [The record](../record.md), [why](../why.md) and [lineage](../lineage.md) preserve attribution, decisions and corrections. An arrangement is a way to discuss that history. It cannot rewrite it.

## Editing and checking the files

The Markdown files are the editable sources. The standalone page embeds one built revision. Update affected titles and links together. A card that changes meaning should keep its previous rationale and identify what needs reconsideration. Use the note in [the discussion history](../record.md#adding-the-next-exchange) when an actual decision is made.

From the owning checkout, rebuild and check with the following commands.

```zsh
cd /Users/james/.agents/docs/working-agreement/rundown
python3 tool/build.py
python3 tool/build.py --check
node tool/check.cjs
```

The [builder](tool/build.py) reads the card files, orders and linked evidence directly. It checks source passages, question references, complete orders and proposed dependency cycles. It produces the HTML, card index and source map. The [model checks](tool/check.cjs) exercise the ordering and review data without a browser. The separate [opening sheet](tool/opening.py) uses Karla and `rsvg-convert`. Its short prompts are editorial examples. Update them when changing the initial nine cards.

The board uses Karla with its SIL Open Font License embedded. Two Font Awesome Pro Plus 7.3.1 Duotone Light icons identify the board and the connections view. [Table columns](tool/icons/table-columns/) and [project diagram](tool/icons/diagram-project/) contain the assets, provenance and license. The [tool sources](tool/) remain separate from the discussion files.
