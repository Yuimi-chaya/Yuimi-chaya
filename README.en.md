<a href="https://yuimi-chaya.github.io/"><img width="100%" src="./assets/night-shift.svg" alt="Yuimi Chaya · 夜喫茶" /></a>

<p align="center">
  <a href="https://yuimi-chaya.github.io/"><img src="./assets/kisara.svg" alt="Engage Kiss · Kisara" /></a>
  <a href="https://yuimi-chaya.github.io/themes/fuyukawa-kagari/"><img src="./assets/fuyukawa.svg" alt="Fuyukawa Kagari" /></a>
  <img src="./assets/live2d.svg" alt="Live2D" />
  <a href="https://github.com/Yuimi-chaya/llm-rp-role-prompt-authoring"><img src="./assets/rp.svg" alt="LLM RP" /></a>
</p>

<p align="center">
  <a href="https://yuimi-chaya.github.io/">Visit Yuimi Lab</a> · <a href="https://github.com/BigPizzaV3/CodexPlusPlus/pulls?q=is%3Apr+author%3AYuimi-chaya+is%3Amerged">My merged PRs</a> · <a href="./README.md">简体中文</a>
</p>

Hi, I'm **Yuimi Chaya**. I take on freelance development work and help maintain [CodexPlusPlus](https://github.com/BigPizzaV3/CodexPlusPlus). Somehow the money always finds its way back into AI subscriptions.

I make wishes, agents write most of the code, and then I show up for the review with questions like this one.

> “Looks great while I scroll. What happens if I stop right here?”

[My blog](https://github.com/Yuimi-chaya/Yuimi-chaya.github.io) has two themes. You can read the same post with different characters, music, and scenes unfolding as you scroll. Try **♥ Engage Kiss** and **✦ Fuyukawa Kagari** above to visit both.

## On my workbench

**[CodexPlusPlus](https://github.com/BigPizzaV3/CodexPlusPlus) · Bugs I meet in daily use**

Why would pasting Markdown freeze Codex even below the character limit? Each line break made the editor split the DOM again. Replacing the selection in one operation brought synchronous processing time down from **2.64 seconds to 16–18 milliseconds** in an isolated Edge test with 16,000 characters and 2,400 line breaks.

[Fixing paste #3679](https://github.com/BigPizzaV3/CodexPlusPlus/pull/3679) · [Keeping wallpapers working across UI changes #3675](https://github.com/BigPizzaV3/CodexPlusPlus/pull/3675) · [Restoring audio input #3701](https://github.com/BigPizzaV3/CodexPlusPlus/pull/3701)

**[Codex development guidelines](https://github.com/Yuimi-chaya/codex-development-guidelines) · How much belongs in AGENTS.md?**

A lot of my work on agent harnesses goes into deciding which rules to cut. A lesson from one debugging session can live in project notes. A standing preference belongs in instructions. I built two independent skills to help with this. One folds your preferences into existing instructions. The other helps a fresh thread pick up where you left off.

Lately I've been experimenting with **Lean 4** to formalize a question. Once we add this rule, does the agent still have a valid way to finish the task?

**[LLM role-play](https://github.com/Yuimi-chaya/llm-rp-role-prompt-authoring) · What would she text back?**

While working with AstrBot, I started asking the model to write the character’s next message from an author’s perspective. A tool might return a full weather report. All she sends you is “Did you bring an umbrella?”

<details>
<summary>🌙 After closing time</summary>

I play FPS games, use my iPhone for Live2D face tracking, and tinker with a dual-PC streaming setup.

As for why I'm still awake…

**Me** — Let me know when the download finishes.<br>
**Agent** — Sure, I'll wait patiently.<br>
**Agent** — It's been three seconds. Let's check the progress.

<img src="./assets/kisara-reaction-rounded.gif" width="260" alt="Kisara reacts" />

</details>
