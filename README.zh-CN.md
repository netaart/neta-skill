# Neta Skill

[English](README.md) | 简体中文

让你的本地 AI 助手（Claude Code、Codex、Cursor、Antigravity 等）直接调用 **[Neta](https://neta.art)** 的创作与发布能力——不需要频繁切换网页或离开当前开发环境，在对话里就能生成多模态素材、操作 Neta 世界、发布可分享的在线网页作品。

## 你能用它做什么

- **生成多模态素材**：直接生成或编辑图片、视频、语音、音乐和 3D 模型，既可保存到本地项目目录，也可写入 Neta 世界作品。
- **发布 Neta 世界网页作品**：把本地做好的 HTML、小游戏或前端构建产物（如 `dist/`）一键同步并发布到指定 Neta 世界，拿到 `neta.art` 可分享链接并支持原地更新。
- **创作世界与互动作品**：在已有或新建的 Neta 世界中配置世界观、角色、场景、小手机与互动剧情（Roleplay / 酒馆卡），也可检索 [Neta Studio](https://neta.art) 的公开模板起步。
- **接入本地项目（Runtime）**：将本地工程目录与宿主对话（Claude Code、Codex、Cursor、Antigravity、Pi 等）接入云端空间继续协作。

## 快速开始

### 1. 安装 Neta CLI 并登录

要求本地已安装 Node.js 24 或更高版本：

```bash
npm install -g @neta-art/neta-cli
neta auth login
```

按终端提示在浏览器中完成登录后，运行下面的命令确认登录成功：

```bash
neta auth whoami
```

### 2. 安装本 Skill

**方式一：一行命令安装（自动识别本地已安装的 AI 助手）**

```bash
npx skills add netaart/neta-skill
```

**方式二：手动复制到对应助手的本地 Skill 目录**

```bash
git clone https://github.com/netaart/neta-skill.git

# Claude Code
mkdir -p ~/.claude/skills && cp -R neta-skill/skills/neta ~/.claude/skills/neta

# Codex
mkdir -p ~/.codex/skills && cp -R neta-skill/skills/neta ~/.codex/skills/neta

# 通用 Agent Skills 目录（Antigravity / Cursor 等）
mkdir -p ~/.agents/skills && cp -R neta-skill/skills/neta ~/.agents/skills/neta
```

### 3. 直接对你的 AI 助手说你想做什么

安装完成后，像平时一样用中文或英文在终端、对话里提需求即可（涉及具体 Neta 世界时，附上 `https://neta.art/world/world_.../studio` 链接或世界 ID）：

- “帮我生成 3 张水彩风格的角色立绘，保存到当前项目的 `./assets` 目录里。”
- “把我当前项目的 `dist/` 发布到 `world_...` 这个 Neta 世界里作为网页作品，给我可分享的链接。”
- “在 `world_...` 世界里导入这张酒馆角色卡，并补齐主要角色设定。”
- “帮我把当前本地项目通过 Runtime 同步到云端空间，不开启屏幕共享。”

## 仓库内容

```text
skills/neta/
├── SKILL.md                   # Skill 主入口（目标校验闸门、执行边界与命令路由）
├── version.json               # 版本信息
├── references/
│   ├── generate.md            # 本机落盘生成与世界内多模态作品生成
│   ├── publish.md             # 从本机到 Neta 世界沙箱的网页作品发布与更新
│   ├── publish-qa.md          # 页面路径、小手机视口与分享预览验收
│   ├── publish-card.md        # 发布完成后的标准交付信息模板
│   └── runtime.md             # 本地目录与多宿主会话的 Runtime 云端同步
└── scripts/
    ├── target_guard.py        # 校验目标是否为真实 Neta 世界（world_...）
    ├── update.py              # 网页作品原地更新两步命令规划器
    └── references.py          # 公开参考空间主题索引
```

## 相关链接

- **Neta Studio**（创建与管理世界、公开作品与模板）：https://neta.art
- **Neta CLI**：https://www.npmjs.com/package/@neta-art/neta-cli

## License

[MIT](LICENSE)
