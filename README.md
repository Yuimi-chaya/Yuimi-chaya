<a href="https://yuimi-chaya.github.io/"><img width="100%" src="./assets/night-shift.svg" alt="Yuimi Chaya · 夜喫茶" /></a>

<p align="center">
  <a href="https://yuimi-chaya.github.io/"><img src="./assets/kisara.svg" alt="Engage Kiss · Kisara" /></a>
  <a href="https://yuimi-chaya.github.io/themes/fuyukawa-kagari/"><img src="./assets/fuyukawa.svg" alt="Fuyukawa Kagari" /></a>
  <img src="./assets/live2d.svg" alt="Live2D" />
  <a href="https://github.com/Yuimi-chaya/llm-rp-role-prompt-authoring"><img src="./assets/rp.svg" alt="LLM RP" /></a>
</p>

<p align="center">
  <a href="https://yuimi-chaya.github.io/">逛逛 Yuimi Lab</a>　·　<a href="https://github.com/BigPizzaV3/CodexPlusPlus/pulls?q=is%3Apr+author%3AYuimi-chaya+is%3Amerged">我的已合并 PR</a>　·　<a href="./README.en.md">English</a>
</p>

嗨，我是 **Yuimi Chaya**。平时接点开发委托，长期参与 [CodexPlusPlus](https://github.com/BigPizzaV3/CodexPlusPlus) 的维护。接单赚来的钱，转头又拿去给 AI 续费了（）

我喜欢把需求许愿给 Agent，代码大多也交给它写。轮到我验收时，画风一般是这样的：

> 「滚动的时候挺好看的。那我停在这里不动呢？」

[我的博客](https://github.com/Yuimi-chaya/Yuimi-chaya.github.io) 有了两套主题。同一篇文章，换个入口，角色、配乐和滚动时发生的事都可以不同。点上面的 **♥ Engage Kiss** 和 **✦ Fuyukawa Kagari** 就能分别进去看看。

## 最近在折腾什么

**[CodexPlusPlus](https://github.com/BigPizzaV3/CodexPlusPlus) · 给「粘贴修复」修了个 bug**

比如，给 Codex 粘贴一段 Markdown，为什么字数没超限，窗口却卡死了？追下去才发现，换行越密，编辑器逐行拆 DOM 的开销就越大。改成一次替换选区后，在 Edge 隔离测试里，同一份 16,000 字符、2,400 个换行的样本，同步耗时从 **2.64 秒降到了 16–18 毫秒**。

[粘贴修复 #3679](https://github.com/BigPizzaV3/CodexPlusPlus/pull/3679) · [让壁纸跟上新版界面 #3675](https://github.com/BigPizzaV3/CodexPlusPlus/pull/3675) · [找回丢失的音频输入能力 #3701](https://github.com/BigPizzaV3/CodexPlusPlus/pull/3701)

**[Agent 开发准则](https://github.com/Yuimi-chaya/codex-development-guidelines/blob/main/README.zh-CN.md) · 到底该往 AGENTS.md 里写多少东西？**

做 Harness Engineering 时，我经常琢磨哪些规则可以删掉。比如「上次踩过的坑」和「以后每次都要遵守的约定」，值得分开放。现在有两个可以单独用的 Skill，一个把你的工作习惯写进已有指令，另一个帮新线程读懂项目、接着上次的进度干活。

最近还在拿 **Lean 4** 做小实验，试着把「加完这条规则，Agent 还有路可走吗？」写成可以检查的命题。

**[LLM RP](https://github.com/Yuimi-chaya/llm-rp-role-prompt-authoring) · 她看到这条消息，会回什么？**

折腾 AstrBot 的时候，我试着让模型站在写作者的角度，续写角色下一条会发来的消息。比如查完天气，后台拿到的是一整份预报，她发来的可能只有一句「你今天带伞了没？」

<details>
<summary>🌙 打烊后还在干嘛？</summary>

打 FPS，拿 iPhone 给 Live2D 做面捕，偶尔研究怎么让另一台电脑把推流也接过去。

至于我为什么还没睡……

**我**：下载完再来找我就好。<br>
**Agent**：好的，我会耐心等待。<br>
**Agent**：三秒过去了，我来看看下载进度。

<img src="./assets/kisara-reaction-rounded.gif" width="260" alt="Kisara 的反应" />

</details>
