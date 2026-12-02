# Fixtures

`replay/stargazing/` is the recorded end-to-end test run ([docs/test-run.md](../docs/test-run.md)), made small for the repo: images as 1280 px JPEG, clips at 480p. Replay mode serves it so the harness can be built, tested and shown with no network calls and no credits. Provider links and job IDs are left out.

**Brand version.** `replay/stargazing/brand/` presents the same film as a brand film for **Lumen & Co.**, a fictional fairy-lights brand (the lights are the product): the brand form (`form.json`), the brief it produces (`brief.md`) and the brand kit (`README.md`). The replay demo starts from this form. The test record itself stays as it ran, with no brand.

**Sound.** `replay/stargazing/audio/` holds the film's ambience and music bed, made on 2 Dec 2026 with ElevenLabs sound-generation from the cue-sheet notes (`scripts/make_replay_sound.py`; plan and asset log alongside). Free-plan audio: non-commercial use with attribution, fine for the demo, not for a brand release.
