# Repair loop

What to do when a generated clip fails a director-eye check (step 27 CHECK) and [shot-doctor](../../shot-doctor/SKILL.md) has chosen a prompt repair (it tries cheaper repairs, such as a trim or a colour match, first). The checks themselves, with their IDs, are in [`../../director-eye/checks/shots.md`](../../director-eye/checks/shots.md); each failure is a record in `checks/verdicts.jsonl` with the check ID, the attempt number and the frames that failed.

## The loop

1. **Read the failures.** Only BLOCK failures force a repair; WARN failures are fixed in the same pass if the fix is cheap, otherwise left for the user.
2. **Look at the failing frames** before changing anything. Name what actually went wrong in one line per failure.
3. **Change only the prompt sections tied to the failed checks** (table below). Everything else stays word for word, so you can tell what fixed it.
4. **Never touch locked text.** Style prefix, identity descriptors, wardrobe phrases and voice prompts stay verbatim. If a check fails *because* locked text is missing or altered, restore it exactly; that's the fix.
5. **Regenerate** as `clips/<shot>_a<n+1>.mp4` and send it back to director-eye.
6. **Stop after 3 attempts.** Mark the shot `needs_user` with a one-line summary of what kept failing, and move on to the next shot.

Log every change: attempt number, which section changed, why. The harness shows this live.

## Which part of the prompt to change

| Failure | First fix | If it fails again |
|---|---|---|
| Face doesn't match the plate; identity jumps mid-clip | Check the identity reference is the master plate with an explicit role and priority; check the descriptors are present verbatim. Reduce head turns and fast motion. | Tighter shot size (the face fills more of the frame); split the action across two shots; for wides, use the faceless anchor and take the face from a close-up. |
| Wrong number of people | Add "the frame contains only [named characters]"; restate each character's position. | Remove background extras near the characters; simplify the background activity. |
| Character in the wrong third or depth; characters swap sides | Restate positions with x-percentages and depth; add the crossing rule and central axis lock. | Lock the camera (locked-off or a tiny push-in only); remove any move that crosses the axis. |
| Outfit wrong | Check the wardrobe locked phrase is present verbatim and the outfit plate is attached as costume reference. | Restate the garment nouns in the continuity block; reduce fabric-heavy motion (wind, spins). |
| Damage or state missing (it "healed") | Restate the state from the continuity sheet in the anchor and the continuity block. | Move the state into the identity reference line ("…with the cut on the left cheek as in Image 1"). |
| Look off (palette, temperature, light direction) | Check the style prefix is present and first, verbatim; remove any line that contradicts it. | Add the matching lighting variant from [style-block.md](style-block.md); state the key light direction. |
| AI artefacts (extra fingers, melting objects, warped architecture, floating props) | Simplify the action to one movement; add finger count and exact hand action for hand shots; add the matching counter from [chinese-prompt-patterns.md](chinese-prompt-patterns.md) §7. | Shorten the duration; split the shot; reduce camera movement. |
| Final frame doesn't match | Rewrite the final-frame line as a concrete composition (who is where, what's sharp). | End the action earlier so the last second is a held state. |
| Eyes dead; acting reads as posing | Send the shot back to acting-director for the acting paragraph; don't rewrite acting yourself. | Tighter shot so the eyes carry it; fewer simultaneous actions. |
| Wrong length | Fix the duration in the output settings to cover the cue-sheet slot. | — |

If one shot keeps failing the same way after the second attempt, the problem is usually the shot design (too much in one shot), not the wording. Say so when marking it `needs_user`.
